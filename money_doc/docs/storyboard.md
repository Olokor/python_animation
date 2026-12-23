# THE MONEY ILLUSION
### Storyboard for a Manim animated documentary (Part 1)

Runtime target: ~19:00 · 1920x1080 · en-US-GuyNeural at +5% · ~2,900 words of narration (≈155 wpm)

---

## Visual identity (applies to every chapter)

| Role | Colour | Hex |
|---|---|---|
| Background | Deep navy | `#0B1426` |
| Background layer 2 (hills, buildings, panels) | Slate navy | `#16223A` |
| Money, wealth, gold | Warm gold | `#E8B84A` |
| Gains, positive balances | Mint green | `#3DDC97` |
| Losses, inflation, warnings | Coral red | `#FF5A5F` |
| Banking, technology, UI | Electric blue | `#3A86FF` |
| Primary text | Off white | `#F2F4F8` |
| Secondary text | Muted grey | `#8A94A6` |

**Typography.** One sans family for everything (Inter or Montserrat, falls back to the system sans). Chapter cards use a heavy weight at 64 to 72 pt. On-screen labels never drop below 28 pt at 1080p. Maximum of roughly 8 words of text on screen at once, outside of formulas and ledgers.

**No subtitles.** Narration is never echoed as on-screen captions. Text appears only when it *is* the visual: a price tag, a ledger entry, a date, a formula, a chapter title.

**Recurring cast.** Built from Manim primitives so they stay consistent: circle head, rounded rectangle body, line limbs, two dot eyes and an arc mouth that can switch between smile, neutral and worried. Each character gets one signature accessory and colour.

| Character | Accessory | Appears in |
|---|---|---|
| **Tama** (Yapese islander) | Woven sash, teal | Ch 2 |
| **Leto** (Yapese trader) | Shell necklace, orange | Ch 2 |
| **Farmer** | Straw hat, wheat sheaf | Ch 3, 4 |
| **Fisher** | Cap, fish | Ch 3 |
| **Baker** | Apron, loaf | Ch 3 |
| **Scribe** | Stylus, clay tablet | Ch 3 |
| **Song merchant** | Round hat, shoulder pole of coin strings | Ch 5 |
| **The Goldsmith** | Leather apron, monocle | Ch 6 |
| **Maya** (modern everyperson, our guide) | Blue jacket, phone | Ch 1, 4, 8, 9, 10, 11, 12 |
| **Sam** (the saver) and **Dev** (the borrower) | Green scarf / red tie | Ch 11 |

**Chapter cards.** Not a fade to black. Each chapter number slides in along a thin gold timeline running across the bottom third of the frame, the chapter title writes itself above it, and the timeline marker advances. This timeline is a running motif: by Chapter 12 it spans from 3000 BCE to today.

**Pattern interrupts.** Every 15 to 30 seconds there is a deliberate change: camera move, transformation, new character, counter, map, or reveal. They are marked ⚡ below.

---

## CHAPTER 1 · THE QUESTION NOBODY ASKS (0:00 to 1:30)

### Scene 1.1 · The cold open (0:00 to 0:32)

**Narration**
> Look at this. A rectangle of paper. Cotton and linen, a little ink.
> It costs a few cents to make.
> And yet, if you dropped it on the street, a stranger would chase it down the block.
> *(pause)*
> Why?

**Visual description**
Pure black. A single US one dollar bill, drawn as a stylised vector (portrait oval left blank, no reproduction of real artwork), fades up from the darkness under a soft gold glow.

**Animation sequence**
1. 2 seconds of black. Camera frame is zoomed in slightly.
2. Bill fades in at 20% opacity, brightens to 100% on "rectangle of paper".
3. On "few cents to make", a tiny red price tag `≈ 3¢` swings in from the corner and dangles.
4. ⚡ On "a stranger would chase it", a gust of wind (curved motion lines) lifts the bill; it flutters across the frame along a bezier path, and a simple silhouette runs in after it.
5. On "Why?", everything freezes. The silhouette and wind fade, the bill drifts back to centre.

**Duration** ~32 s
**Transition** Camera pushes slowly into the bill.

### Scene 1.2 · The particle burst (0:32 to 0:55)

**Narration**
> Because this isn't really paper.
> It's a claim. A promise. A number in someone's ledger.
> It's the same thing as the balance on your phone, the gold in a vault, and the loan your bank approved this morning.

**Visual description**
The bill dissolves into ~400 small gold dots that reassemble into the forms money takes.

**Animation sequence**
1. ⚡ On "isn't really paper", the bill shatters into dots (each dot animates outward with slight randomised delay, using `LaggedStart`).
2. Dots stream into four clusters in quadrants, each morphing into an icon: a phone showing `$2,450.18`, a stack of gold bars, a stack of coins, a ledger page with ticking lines.
3. On "the loan your bank approved", a blue bank building rises in the centre and dashed arrows connect it to all four icons.
4. All four icons and the bank collapse into a single bright point.

**Duration** ~23 s
**Transition** The point flares and goes dark.

### Scene 1.3 · The question (0:55 to 1:30)

**Narration**
> Every day, billions of people swap these numbers and pieces of paper for food, rent, fuel and time.
> We trust money completely. Most of us have never asked what it actually is.
> Where did it come from? Who creates it? And why does the same amount buy less every year?
> *(pause)*
> By the end of this video, you'll know. And you might never look at your money the same way again.

**Visual description**
A 2x2 montage of everyday money moments, then the central question.

**Animation sequence**
1. Four vignettes slide in one after another as tiles: cash passing hand to hand; Maya checking her phone balance; a supermarket card terminal printing `APPROVED`; a press stamping out sheets of notes.
2. On "never asked what it actually is", the tiles shrink and recede into the background, dimmed.
3. ⚡ The three questions appear one at a time in white, each pushing the previous one up and fading it.
4. Black. Large gold text writes itself: **WHAT IS MONEY ACTUALLY WORTH?** Hold for 2 s in silence.
5. The question collapses into the gold timeline at the bottom of frame. Chapter 2 marker slides in.

**Duration** ~35 s
**Transition** Timeline marker moves left to "c. 1000 CE?" and the bottom-third timeline becomes the horizon line of an ocean.

---

## CHAPTER 2 · THE ISLAND WHERE STONES ARE MONEY (1:30 to 3:15)

### Scene 2.1 · Arrival on Yap (1:30 to 1:55)

**Narration**
> In the western Pacific, in what is today the Federated States of Micronesia, there's a small group of islands called Yap.
> For centuries, the people of Yap used one of the strangest forms of money ever recorded.
> Stone.

**Visual description**
⚡ Animated world map, camera zooms from a full globe outline into the Pacific, then to a dot labelled **Yap**. The map dissolves into an illustrated island: layered parallax hills, two palm trees, a thatched house, sea in the foreground with sine-wave waves rolling in.

**Animation sequence**
1. World map fades in; camera zooms (`self.camera.frame.animate`) toward Micronesia.
2. Map morphs to the island illustration; waves animate continuously via a single updater on a `ValueTracker` (removed at scene end).
3. On "Stone", a huge limestone disc with a centre hole rises from behind the hill and settles beside the house, with a dust puff.

**Duration** ~25 s
**Transition** Camera eases toward the stone.

### Scene 2.2 · Rai stones (1:55 to 2:25)

**Narration**
> These are called rai. Large discs of limestone with a hole in the middle.
> The limestone didn't even come from Yap. It was quarried on Palau, hundreds of kilometres away, and carried back by canoe and raft.
> Some stones were small enough to carry. The largest are more than three metres across and weigh several tonnes.

**Visual description**
Scale comparison and the journey from Palau.

**Animation sequence**
1. Label `RAI` appears beside the stone.
2. ⚡ Inset map: a dashed route animates from **Palau** to **Yap** with a canoe icon riding along it, distance label `~400 km`.
3. Back on the island, a row of stones from hand-sized to giant slides in; Tama walks in and stands next to the largest stone for scale. A height bar measures `3.6 m`, and a counter rolls up to `~4 TONNES`.

**Duration** ~30 s
**Transition** Leto walks in from the right.

### Scene 2.3 · The transaction (2:25 to 2:50)

**Narration**
> Here's the strange part. When a large stone changed hands, nobody moved it.
> The two parties agreed, the community witnessed it, and everyone simply knew: this stone now belongs to someone else.
> The stone stayed exactly where it was. Only the ownership moved.

**Visual description**
Tama (owner) and Leto want to exchange. Leto offers something valuable (a canoe drawn beside him).

**Animation sequence**
1. Speech bubbles with icons only, no words: Leto shows canoe, Tama points at stone. Both nod.
2. Three villagers appear on the hill behind them and nod (the "witnesses").
3. ⚡ A glowing teal ownership ring sits above the stone with Tama's colour. It detaches, travels in an arc and re-forms as an orange ring with Leto's colour. The stone does not move; a subtle pulse on it emphasises this.
4. Canoe slides across to Tama. Both characters switch to smiles.

**Duration** ~25 s
**Transition** Sky darkens; a storm rolls in.

### Scene 2.4 · The stone at the bottom of the sea (2:50 to 3:15)

**Narration**
> There's a famous story from Yap, recorded by the American anthropologist William Furness in 1910.
> A family's ancestors were bringing a giant stone home when a storm struck. The stone sank to the bottom of the sea.
> Nobody had seen it in generations. Yet the island still treated that family as its owner, and the stone kept its value.
> *(pause)*
> Which tells you something important. Money isn't always about the object. It's about trust, acceptance and shared agreement.

**Visual description**
Night storm at sea, then underwater.

**Animation sequence**
1. A raft with a stone lashed to it rides choppy waves; lightning flashes (white full-frame rectangle at 30% for 2 frames).
2. ⚡ The raft tips; the stone slides off and sinks. Camera follows it down below the waterline into a dark blue gradient; it settles on the sea floor among simple seaweed shapes.
3. Camera rises back to the island, daylight. The family stands on shore; an ownership ring floats over the *water* where the stone lies, still glowing.
4. Takeaway text writes in three beats, each word lighting gold: **TRUST · ACCEPTANCE · AGREEMENT**.
5. Accuracy note in narration framing: rai were used mostly for major social and ceremonial exchanges, not daily shopping. The script says "a famous story", not a universal rule.

**Duration** ~25 s
**Transition** ⚡ The sunken stone glows, rises out of the water toward camera and morphs: stone disc → gold coin → paper note → phone balance `$10,000.00`. The phone balance shrinks into the timeline marker for Chapter 3.

---

## CHAPTER 3 · WHERE DID MONEY ACTUALLY COME FROM? (3:15 to 4:45)

### Scene 3.1 · The textbook story (3:15 to 3:40)

**Narration**
> Most textbooks tell the origin of money like this.
> A farmer has wheat and wants fish. The fisher has fish, but wants bread. The baker wants wheat, but has nothing the fisher needs.
> Nobody can trade. So, the story goes, people invented money to escape barter.

**Visual description**
Three characters in a triangle with their goods. Thought bubbles show what each wants.

**Animation sequence**
1. Farmer, Fisher, Baker walk in to three points.
2. Thought bubbles pop: farmer wants fish, fisher wants bread, baker wants wheat.
3. ⚡ Arrows try to connect; each red arrow snaps with an ✕ when the wants don't match. Faces switch to worried.
4. A coin drops into the centre of the triangle; all three arrows turn green. Label: `THE BARTER STORY`.

**Duration** ~25 s
**Transition** The label gets a red question mark stamped on it.

### Scene 3.2 · What the evidence shows (3:40 to 4:05)

**Narration**
> It's a neat story. The trouble is that anthropologists have struggled to find a society that ran mainly on barter between neighbours.
> Barter certainly existed, especially between strangers and across borders. But inside communities, people more often relied on something else: obligations. You help me today, I help you later. Gifts, favours and debts, remembered and tracked.

**Visual description**
The same three characters, now as neighbours in a small village.

**Animation sequence**
1. The triangle relaxes into a village street; houses slide up behind.
2. Farmer gives wheat to the baker with no coin. ⚡ A faint gold thread links them, and a small floating tag `OWES` appears on the baker.
3. Baker gives bread to the fisher: another thread. Fisher gives fish to the farmer: another. The threads form a woven web over the village.
4. A side panel shows two boxes: `BARTER: strangers, borders` and `CREDIT: neighbours, communities`.

**Duration** ~25 s
**Transition** The web of threads pulls together into a clay tablet.

### Scene 3.3 · Mesopotamia (4:05 to 4:30)

**Narration**
> In ancient Mesopotamia, more than five thousand years ago, temples and palaces kept careful records on clay tablets.
> Barley and silver served as units of account. A farmer could borrow seed or tools in spring and promise to repay after the harvest, and a scribe would press that promise into clay.
> Some of the earliest writing we have isn't poetry. It's accounting.

**Visual description**
Mesopotamian marketplace: ziggurat silhouette in the background, mudbrick stalls midground, characters foreground.

**Animation sequence**
1. Clay tablet zooms back to reveal the marketplace (camera pull-back).
2. Farmer receives a plough from a temple official; the Scribe presses wedge marks (cuneiform-style strokes drawn as small triangles) into a tablet.
3. ⚡ A season clock spins from a sprout icon to a full wheat icon. Farmer returns with sacks of barley; the tablet entry is struck through.
4. Units appear as icons on a shelf: barley sack, silver weight labelled `SHEKEL`.

**Duration** ~25 s
**Transition** The tablet slides onto the gold timeline and becomes its first marker.

### Scene 3.4 · The timeline (4:30 to 4:45)

**Narration**
> Coins came much later. Around the late seventh century BCE, in the kingdom of Lydia, in what is now Turkey, people began stamping lumps of electrum, a natural gold and silver alloy.
> So money didn't arrive in one single invention. Different societies built it in different ways, over thousands of years.

**Visual description**
⚡ Full-width animated timeline, camera tracking along it.

**Animation sequence**
1. Markers drop in as the camera pans: `c. 3000 BCE · Clay debt records (Mesopotamia)`, `c. 1750 BCE · Laws regulating loans and interest (Hammurabi)`, `c. 630–600 BCE · First stamped coins (Lydia)`.
2. A small electrum coin with a lion head stamp spins on the Lydia marker.
3. Branches split off the main line to suggest parallel paths: `China: bronze tool-shaped money`, `India: punch-marked coins`.

**Duration** ~15 s
**Transition** The Lydian coin rolls off the timeline and lands on a ruler.

---

## CHAPTER 4 · MONEY AS A MEASURING TOOL (4:45 to 6:00)

### Scene 4.1 · Units (4:45 to 5:10)

**Narration**
> To understand what money does, think about a ruler.
> A metre is useful because it's the same everywhere. A table measured today and the same table measured next year come out identical.
> A clock does the same for time. An hour is always an hour.
> Money is supposed to do the same thing for value. It lets us compare a loaf of bread with a haircut, or a month of work with a car.

**Visual description**
Clean measuring metaphors on a minimal stage.

**Animation sequence**
1. Ruler measures a table; tick marks light up, `1.2 m` appears.
2. ⚡ Calendar flips `2026 → 2027`; ruler measures again, still `1.2 m`, green check.
3. Clock face beside it; minute hand sweeps a full revolution, `1 HOUR`.
4. Bread, scissors, a calendar page and a car icon line up on a scale bar with price labels.

**Duration** ~25 s
**Transition** ⚡ The ruler morphs into a dollar bill, tick marks becoming its border pattern.

### Scene 4.2 · The stretching ruler (5:10 to 6:00)

**Narration**
> Here's the catch. Imagine a ruler that slowly shrinks a little every year.
> That's what happens to money when prices rise.
> Say Maya takes fifty dollars to the shop. Today it buys bread, milk, rice and fuel.
> Years later, she brings the exact same fifty dollars. The note hasn't changed. But the basket has fewer things in it.
> Economists call the number on the note the nominal value. What it can actually buy is the real value, or purchasing power. Keep that distinction in mind. It drives everything that follows.

**Visual description**
Maya at a shop counter with a basket. Illustrative figures, labelled as such.

**Animation sequence**
1. The bill becomes a ruler again and visibly shrinks by 5% with each year counter tick (`Year 1, 2, 3...`).
2. Cut to shop: Maya holds a `$50` note. Four items with price tags fill her basket: bread `$5`, milk `$8`, rice `$17`, fuel `$20`. Running total counts to `$50`.
3. ⚡ Year counter spins forward `+10 years`. Tags flip like a departure board to bread `$6.40`, milk `$10.20`, rice `$21.70`, fuel `$25.50`. Fuel drops out of the basket with a soft bounce. Maya's face goes neutral to worried.
4. Split label under the note: `NOMINAL: $50` (white, unchanged) and `REAL: ≈ $39 of today's goods` (red, shrinking bar). Small caption `illustrative`.

**Duration** ~50 s
**Transition** Camera pans left across the shop wall, which morphs into a long Chinese street.

---

## CHAPTER 5 · THE BIRTH OF PAPER MONEY (6:00 to 7:30)

### Scene 5.1 · Heavy iron (6:00 to 6:25)

**Narration**
> China, the early eleventh century, during the Song dynasty.
> In Sichuan, the local coins were made of iron. Iron is cheap, so you needed a lot of it. Buying a bolt of silk could mean hauling kilograms of coins across town.

**Visual description**
Song-era street: curved tiled rooftops in the background, lanterns midground, a market stall foreground.

**Animation sequence**
1. Timeline marker `c. 1000s CE · Sichuan, Song China` appears and fades.
2. Song merchant enters carrying a shoulder pole loaded with strings of square-holed coins, bending under the weight. Sweat drops.
3. ⚡ A scale appears: silk bolt on one side, coins piling on the other until it balances; counter reads `≈ 1,000s of coins`.

**Duration** ~25 s
**Transition** The merchant stops in front of a shop with a sign showing a scroll icon.

### Scene 5.2 · Receipts become money (6:25 to 6:55)

**Narration**
> So merchants found a shortcut. Leave your coins with a trusted deposit house, take a paper receipt instead.
> Then something clever happened. People began paying each other with the receipts themselves. Why fetch the iron when everyone accepts the paper?
> By 1024, the Song government had taken over issuing these notes, called jiaozi. It was one of the first government-issued paper currencies in the world.

**Visual description**
Deposit house interior: chest, counter, clerk.

**Animation sequence**
1. Coins pour into a chest; a paper receipt rises out of the counter with a red seal stamp.
2. ⚡ Receipt passes hand to hand down a line of four traders, each one taking goods in return. The chest stays put. (Echoes the Yap ownership ring deliberately.)
3. A government seal slams onto a new note design: `JIAOZI · 1024`. Three advantage icons pop in beside it with one-word labels: `LIGHT`, `FAST`, `PORTABLE`.

**Duration** ~30 s
**Transition** Notes fan out and start multiplying.

### Scene 5.3 · Too many notes (6:55 to 7:30)

**Narration**
> But paper has a temptation that iron doesn't. It's easy to make more.
> Picture a market with a fixed amount of goods. Ten baskets of rice. If the amount of money chasing those baskets doubles, and nothing else changes, sellers can raise prices.
> Over the following centuries, Chinese governments did exactly that during wars and crises. Notes were printed faster than the economy grew, and their value collapsed.
> The lesson isn't that paper money is doomed. It's that money only works while people trust that it won't be issued without limit.

**Visual description**
A clean economic diagram built on the marketplace.

**Animation sequence**
1. Ten rice baskets line up on a shelf; above them a stack of 10 notes; a price tag `1 note / basket`.
2. ⚡ Notes double to 20, then 40, each step with a counter. Baskets stay at 10 (they pulse to show they're unchanged). Price tag climbs `2 → 4 notes`, turning red.
3. Inset timeline: `1100s–1200s · Southern Song wartime issuance`, `1300s · Yuan and early Ming paper inflation`.
4. Text: **MONEY GROWS · GOODS DON'T · PRICES RISE** fades in as three linked boxes, with a small qualifier underneath: `when output can't keep up`.

**Duration** ~35 s
**Transition** ⚡ A note blows off the shelf, drifts westward across an animated map from China to London, and lands on a wooden counter.

---

## CHAPTER 6 · THE GOLDSMITH AND THE BANKING REVOLUTION (7:30 to 9:00)

### Scene 6.1 · London, 1600s (7:30 to 7:55)

**Narration**
> London, the middle of the 1600s. The city is wealthy, crowded and nervous.
> In 1640, King Charles the First seized gold that merchants had stored for safekeeping in the Royal Mint. After that, merchants wanted somewhere else to keep their gold.
> They turned to goldsmiths, who already had strong vaults.

**Visual description**
Timber-framed street: overhanging upper storeys, a sign reading `GOLDSMITH` with a ring icon, cobblestones foreground. Parallax: background buildings move slower than foreground.

**Animation sequence**
1. Camera pans along the street (two-speed parallax).
2. ⚡ Brief flashback inset: a crown icon, a vault labelled `MINT`, gold bags leaving it with red arrows. `1640`.
3. Back on the street: a merchant walks in carrying a gold bag toward the goldsmith's door.

**Duration** ~25 s
**Transition** Camera pushes through the shop door into the interior.

### Scene 6.2 · Gold, receipts, loans (7:55 to 8:30)

**Narration**
> The merchant hands over his gold. The goldsmith locks it in the vault and writes a receipt.
> Just like in China, the receipts start circulating. Paying with paper is easier than paying with gold.
> Now the goldsmith notices something. On a normal day, only a small share of depositors come back for their gold. Most of it just sits there.
> So he starts lending. Sometimes the gold itself, and increasingly, extra receipts. And he charges interest.

**Visual description**
Shop interior: counter left, open vault right with 100 coins in a 10x10 grid.

**Animation sequence**
1. Gold coins pour from the bag into the vault grid; counter `GOLD IN VAULT: 100`.
2. Receipt prints: `CLAIM: 100 GOLD`. It walks off with a character, then changes hands outside the window.
3. ⚡ Over a montage of "days" (sun icon cycling), only 5 to 10 coins leave and return. A bar shows `typical daily withdrawals ≈ 10%`.
4. Goldsmith writes new receipts for a borrower; each new receipt gets a red interest tag `+5%`.

**Duration** ~35 s
**Transition** The receipts stack up next to the vault.

### Scene 6.3 · The 100 coin vault (8:30 to 8:50)

**Narration**
> Let's count. One hundred gold coins in the vault. But now there are claims out there for two hundred, three hundred coins.
> As long as everyone doesn't show up at once, it works. If they do, it's a run, and the goldsmith can't pay.
> To be clear, this is a simplified historical picture of what over-issuing claims looks like. Modern banks work differently, and we'll get to exactly how.

**Visual description**
A two-column comparison.

**Animation sequence**
1. Left column: `GOLD: 100` (static). Right column: `CLAIMS` counter rolls `100 → 200 → 300`.
2. A ratio dial swings from green to amber to red.
3. ⚡ A crowd of silhouettes rushes the door. Coins fly out until the grid is empty while receipts are still being waved: `RUN`.
4. A clean caption: `simplified illustration`.

**Duration** ~20 s
**Transition** Crowd dissolves; the vault door closes and becomes a grand columned facade.

### Scene 6.4 · The Bank of England (8:50 to 9:00)

**Narration**
> In 1694, the Bank of England was founded to lend money to a government at war. Its notes, and the system of central banking that grew around it, would shape money for the next three centuries.

**Visual description**
Classical bank facade with columns, `1694` engraved in the pediment.

**Animation sequence**
1. Facade builds column by column (`LaggedStart` of `Create`).
2. Timeline marker `1694 · Bank of England` drops onto the gold timeline.
3. A note slides out of the doors toward camera.

**Duration** ~10 s
**Transition** ⚡ The note zooms past camera, revealing a world map at night.

---

## CHAPTER 7 · THE GOLD STANDARD AND 1971 (9:00 to 10:45)

### Scene 7.1 · Bretton Woods (9:00 to 9:35)

**Narration**
> Fast forward to July 1944. The Second World War isn't over yet, but forty-four nations send delegates to Bretton Woods, New Hampshire, to design the money system that would follow it.
> The deal looked like this. Other currencies were pegged to the US dollar at fixed but adjustable rates. And the dollar was tied to gold, at thirty-five dollars per ounce.
> Foreign central banks could hand the United States thirty-five dollars and get an ounce of gold back. Ordinary people couldn't.

**Visual description**
Stylised world map (simple continent outlines), nodes for major currencies.

**Animation sequence**
1. Marker `JULY 1944 · Bretton Woods`.
2. Currency nodes light up: `£`, `FRF`, `DM`, `¥`, `ITL`, others.
3. ⚡ Lines draw from each node into a central `$` node over the US, like a hub. Then a single thick gold chain links `$` to a gold bar icon.
4. Big centred tag: **$35 = 1 TROY OUNCE OF GOLD**.
5. A small gate icon labelled `central banks only` sits on the chain.

**Duration** ~35 s
**Transition** Camera pushes into the US gold reserve.

### Scene 7.2 · Pressure builds (9:35 to 10:05)

**Narration**
> For a while, it worked. But through the 1960s, the United States spent heavily, on the Vietnam War and on programs at home, and more and more dollars piled up overseas.
> Eventually there were far more dollars held abroad than gold in American vaults to back them. Other countries noticed. Some started asking for their gold.

**Visual description**
A seesaw: dollars held abroad on one side, US gold on the other.

**Animation sequence**
1. Year counter rolls `1950 → 1970`.
2. ⚡ Dollar notes rain onto the left side; the gold stack on the right side shrinks bar by bar. The seesaw tilts further each year.
3. Ship icons sail from the US toward Europe, carrying gold bars away.
4. The chain between `$` and gold starts to glow red and creak (small shake animation).

**Duration** ~30 s
**Transition** An old CRT television slides into frame.

### Scene 7.3 · August 15, 1971 (10:05 to 10:30)

**Narration**
> On Sunday evening, August 15, 1971, President Richard Nixon went on television.
> He announced that the United States would stop converting dollars into gold for foreign governments. People called it closing the gold window.
> It was presented as temporary.
> *(pause)*
> It never came back.

**Visual description**
A boxy television with a static silhouette of a man at a desk (no likeness of the real person). Date on screen.

**Animation sequence**
1. TV powers on with a scanline flicker. Screen shows `AUG 15, 1971` and a desk silhouette.
2. Camera moves into the screen; it becomes the map again with the `$` to gold chain.
3. ⚡ On "stop converting", the chain snaps in slow motion: links fly apart, the gold bar drops out of frame, and the `$` node floats free.
4. Two-second silent hold on "It never came back."

**Duration** ~25 s
**Transition** Timeline zooms in on the early 1970s.

### Scene 7.4 · The transition to fiat (10:30 to 10:45)

**Narration**
> It wasn't one clean break. A new set of fixed rates was agreed that December. By 1973, the major currencies were floating against each other. By 1976, the rules were formally rewritten.
> What's left is the system we have today: fiat money. Its value rests on law, on trust in institutions, and on how carefully it's managed.

**Visual description**
⚡ A zoomed timeline segment.

**Animation sequence**
1. Markers in sequence: `AUG 1971 · Gold window closed`, `DEC 1971 · Smithsonian Agreement`, `1973 · Major currencies float`, `1976 · Jamaica Accords formalise it`.
2. The currency nodes on the map detach from the hub and bob independently, connected by thin flexible lines.
3. Text: **FIAT** forms in the centre, with three small pillars underneath: `LAW · TRUST · MANAGEMENT`.

**Duration** ~15 s
**Transition** ⚡ The word FIAT shrinks into the glowing screen of a phone in Maya's hand.

---

## CHAPTER 8 · HOW BANKS CREATE MONEY TODAY (10:45 to 12:45)

### Scene 8.1 · The myth (10:45 to 11:10)

**Narration**
> Here's what most people think a bank does. You deposit your savings. The bank keeps some, and lends the rest out to someone else.
> It's an understandable picture. It's also mostly backwards.
> In 2014, the Bank of England published a paper explaining it plainly. When a commercial bank makes a loan, it doesn't hand over someone else's savings. It creates a brand new deposit.

**Visual description**
A flow diagram that gets overturned.

**Animation sequence**
1. Diagram: `SAVER → BANK → BORROWER` with coins flowing left to right.
2. ⚡ On "mostly backwards", the diagram spins 180° and greys out; a red ✕ stamp.
3. A document icon `BANK OF ENGLAND · QUARTERLY BULLETIN · 2014` slides in, then a key line from it is paraphrased in large type: **LOANS CREATE DEPOSITS**.

**Duration** ~25 s
**Transition** Camera moves into a modern bank lobby.

### Scene 8.2 · The loan (11:10 to 11:45)

**Narration**
> Let's watch it happen. Maya walks into a bank and asks for a ten thousand dollar loan.
> The bank checks her income and credit history. She's approved.
> Now watch her account. Zero. Then ten thousand dollars.
> No vault was opened. No one else's balance went down. The money is new.

**Visual description**
Clean modern bank UI aesthetic: blue panels, rounded corners.

**Animation sequence**
1. Maya approaches a counter; a banker character with a headset sits behind a monitor.
2. Monitor shows a loan form; three checks tick green: `INCOME ✓`, `CREDIT HISTORY ✓`, `APPROVED ✓`.
3. ⚡ Cut to Maya's phone, large: balance counter animates `$0.00 → $10,000.00` with an easing curve, and a green `+$10,000` toast.
4. Inset: another customer's balance `$4,200.00` stays unchanged, and a vault door stays closed (lock icon).

**Duration** ~35 s
**Transition** ⚡ Camera zooms through the phone screen into the bank's books.

### Scene 8.3 · The balance sheet (11:45 to 12:15)

**Narration**
> Here's what happened inside the bank's books. Two entries, at the same moment.
> On the asset side: a ten thousand dollar loan. Maya now owes the bank money, and that promise is valuable to the bank.
> On the liability side: a ten thousand dollar deposit. The bank now owes Maya money she can spend.
> Both sides grow together. That's how new money enters the economy. And when Maya repays the loan, the process runs in reverse, and that money disappears.

**Visual description**
A T-account balance sheet filling most of the frame.

**Animation sequence**
1. Two-column table builds: `BANK ASSETS` (left, blue header), `BANK LIABILITIES` (right, blue header).
2. ⚡ Simultaneously: left row writes `+ $10,000 LOAN TO MAYA`, right row writes `+ $10,000 MAYA'S DEPOSIT`. A bracket connects them with label `created together`.
3. Totals at the bottom of each column tick up in sync.
4. Repayment preview: a reverse arrow, both rows dim and shrink to `$0`, a puff effect. Label: `repayment destroys money`.

**Duration** ~30 s
**Transition** The balance sheet slides left; a row of limiters appears on the right.

### Scene 8.4 · The limits (12:15 to 12:45)

**Narration**
> So can banks just type in any number they like? No.
> Each loan has to be backed by the bank's own capital, so it can absorb losses. The bank must hold enough liquid assets to pay depositors who move money away. Lending to people who won't repay loses money.
> Banks also need willing borrowers, and the central bank's interest rate makes borrowing cheaper or more expensive. On top of all that sit regulators.
> Money creation is real. But it's fenced in.

**Visual description**
A money tap (the bank) with six valves along a pipe.

**Animation sequence**
1. A pipe from the bank to the economy; `NEW DEPOSITS` flow as gold particles.
2. ⚡ Six valves appear one by one as their concept is spoken, each with an icon and one-word label: `CAPITAL` (shield), `LIQUIDITY` (water drop), `CREDIT RISK` (warning triangle), `DEMAND` (person with question mark), `POLICY RATE` (percent dial), `REGULATION` (gavel).
3. As each valve appears, the flow visibly narrows.
4. A fence wraps around the whole pipe: **REAL, BUT FENCED IN**.

**Duration** ~30 s
**Transition** Maya's $10,000 balance pulls out of the pipe and becomes a loan document.

---

## CHAPTER 9 · UNDERSTANDING INTEREST AND DEBT (12:45 to 14:15)

### Scene 9.1 · The loan terms (12:45 to 13:10)

**Narration**
> Back to Maya's loan. Ten thousand dollars at eight percent a year, repaid monthly over three years.
> That gives her a monthly payment of about three hundred and thirteen dollars.
> Three hundred and thirteen, times thirty-six months, is about eleven thousand two hundred and eighty dollars. The extra twelve hundred and eighty is interest. The price of borrowing.

**Visual description**
A loan document card, then a stacked bar.

**Animation sequence**
1. Loan card: `PRINCIPAL $10,000 · RATE 8% / yr · TERM 36 months`.
2. ⚡ A calculator-style counter computes `MONTHLY PAYMENT ≈ $313.36`.
3. Stacked bar builds: blue segment `PRINCIPAL $10,000` + gold segment `INTEREST ≈ $1,281` = `TOTAL ≈ $11,281`.

**Duration** ~25 s
**Transition** The bar tips over and becomes the x axis of a chart.

### Scene 9.2 · Amortization (13:10 to 13:40)

**Narration**
> Each payment does two jobs. Part of it covers the interest that's built up that month. The rest pays down the original loan, the principal.
> In month one, about sixty-seven dollars of her payment is interest. By the final month, it's barely two.
> Watch the outstanding balance. It drops a little faster each month, because less of every payment goes to interest.

**Visual description**
Manim `Axes` chart: months 0 to 36 on x, balance $0 to $10,000 on y.

**Animation sequence**
1. Axes create. A red curve traces the outstanding balance from $10,000 to $0 using the exact amortization formula.
2. A moving dot rides the curve with a `DecimalNumber` balance readout.
3. ⚡ Beneath, monthly payment bars stack up, each split into gold (interest) and blue (principal). The gold portion visibly shrinks month by month.
4. Callouts at month 1 (`interest $66.67`) and month 36 (`interest $2.07`).

**Duration** ~30 s
**Transition** Camera pulls back from the chart to a city-wide view.

### Scene 9.3 · Where the money circulates (13:40 to 14:15)

**Narration**
> Here's a question people often get wrong. If every loan creates only the principal, where does the money to pay interest come from?
> The answer is that money moves. The bank uses interest income to pay its staff, its suppliers and shareholders, and to cover losses. That money flows back into the economy, into wages and businesses. Some of it ends up in Maya's pay cheque.
> At the same time, new loans are created and old ones repaid. Money is always being born, spent, earned and retired.
> Interest doesn't require someone else to borrow more. It requires money to keep circulating.

**Visual description**
A circular economy diagram.

**Animation sequence**
1. Nodes in a ring: `MAYA`, `BANK`, `BANK STAFF`, `SHOPS`, `MAYA'S EMPLOYER`.
2. ⚡ Gold particles flow: Maya → Bank (`repayment + interest`), Bank → Staff (`wages`), Staff → Shops (`spending`), Shops → Employer (`revenue`), Employer → Maya (`salary`). The loop runs continuously for a few beats (updater on a `ValueTracker`, removed after).
3. Small side faucet labelled `NEW LOANS` adds particles; a drain labelled `REPAYMENTS` removes some.
4. Highlight via `Circumscribe` around the full loop: **MONEY CIRCULATES**.

**Duration** ~35 s
**Transition** The ring collapses into a single $100 note in Maya's hand.

---

## CHAPTER 10 · INFLATION AND THE LOSS OF PURCHASING POWER (14:15 to 15:45)

### Scene 10.1 · The same hundred dollars (14:15 to 14:45)

**Narration**
> Imagine you have one hundred dollars. Today it fills a basket with groceries.
> Ten years later, you walk into the same shop with the same hundred dollars.
> The note hasn't changed. But the basket is lighter.
> *(pause)*
> That gap is inflation. The general rise in prices over time. Its mirror image, falling prices, is deflation.

**Visual description**
Maya in the shop from Chapter 4, deliberately repeated so the viewer recognises the setting.

**Animation sequence**
1. Maya holds `$100`; the basket fills with eight items, total counter hits `$100`.
2. ⚡ The shop ages: walls shift colour, a calendar flips through ten years rapidly, a shelf price board ticks up.
3. Items fly out of the basket one at a time until six remain. Maya looks at the half-empty basket while holding the identical note. Hold 2 seconds in silence (emotional beat).
4. Words appear: **INFLATION ↑ prices**, **DEFLATION ↓ prices**.

**Duration** ~30 s
**Transition** The basket morphs into a stylised bar chart.

### Scene 10.2 · Measuring it (14:45 to 15:05)

**Narration**
> Governments track this using a price index. In many countries it's called the Consumer Price Index, or CPI. Statisticians price a typical basket of goods and services each month, and watch how its cost changes.
> If your salary rises five percent but prices rise seven, your nominal income went up. Your real income went down.

**Visual description**
CPI basket, then a nominal versus real income comparison.

**Animation sequence**
1. A CPI basket icon with category slices: housing, food, transport, health, other.
2. ⚡ Two bars side by side: `SALARY +5%` (green, grows), `PRICES +7%` (red, grows taller). A third bar appears: `REAL INCOME −2%` (red, shrinks).

**Duration** ~20 s
**Transition** The bars reshape into a formula.

### Scene 10.3 · Compounding (15:05 to 15:45)

**Narration**
> Inflation compounds. Each year's price rise builds on the last.
> Here's the formula. Future purchasing power equals present purchasing power, divided by one plus the inflation rate, raised to the number of years.
> At two percent a year, one hundred dollars is worth about eighty-two dollars in today's money after ten years. Sixty-seven after twenty. And after thirty-five years, almost exactly half.
> Two percent is a common target for central banks like the US Federal Reserve, the European Central Bank and the Bank of England. It isn't universal. Many countries target higher ranges, and actual inflation often misses the target in either direction.

**Visual description**
Formula, then a curve that the viewer watches decline.

**Animation sequence**
1. `MathTex`: $PP_{future} = \dfrac{PP_{present}}{(1 + r)^{n}}$. Each symbol highlights as named (bookmarks).
2. Substitution animates: $r = 0.02$.
3. ⚡ Axes: years 0 to 35, purchasing power $0 to $100. A gold curve draws from $100 downward. A dot travels along it with a live `DecimalNumber`.
4. Dot pauses at milestones with drop lines: `10 yrs · $82.03`, `20 yrs · $67.30`, `35 yrs · $50.00`. At 35 years, a $100 note visually tears in half.
5. Side note card: `2% · Fed, ECB, BoE` and `Other targets vary`.

**Duration** ~40 s
**Transition** ⚡ The screen splits down the middle with a vertical wipe.

---

## CHAPTER 11 · SAVERS VERSUS BORROWERS (15:45 to 17:00)

### Scene 11.1 · Split screen (15:45 to 16:20)

**Narration**
> Meet Sam and Dev.
> Sam keeps ten thousand dollars in cash at home. Dev borrows ten thousand dollars at a fixed rate.
> Now add three percent inflation a year for ten years.
> Sam's ten thousand is still ten thousand on paper. In today's money, it buys only about seven thousand four hundred dollars of goods.
> Dev's debt is still ten thousand on paper too. But in real terms, it has also shrunk. And if his wages rise with prices, repaying it gets easier over time.

**Visual description**
Left half: Sam with a cash box, green accent. Right half: Dev with a loan document, red accent. Shared year counter at top centre.

**Animation sequence**
1. Vertical divider; each character walks into their half.
2. Left: cash box `$10,000`. Right: loan card `OWES $10,000`.
3. ⚡ Year counter runs `0 → 10`, inflation ticker `3% / yr`. Both nominal labels stay at `$10,000`.
4. Left: a ghost overlay bar shrinks to `REAL ≈ $7,441`. Right: a ghost bar for the debt shrinks the same way to `REAL ≈ $7,441`, and a wage bar beside Dev rises.

**Duration** ~35 s
**Transition** A "BUT" card stamps across the divider.

### Scene 11.2 · It depends (16:20 to 17:00)

**Narration**
> Does that mean borrowers always win and savers always lose? No.
> Dev pays interest, which can more than cancel out the effect of inflation. If his rate is higher than inflation, the loan still costs him in real terms. If he loses his job, the debt doesn't shrink at all.
> And Sam didn't have to keep cash under the mattress. Savings accounts, bonds and investments can earn returns that keep pace with, or beat, inflation. Taxes, wage growth and the loan's terms all change the outcome.
> The real lesson isn't stop saving. It's this. Keep an emergency fund you can reach quickly. Put long-term money somewhere it can grow. And borrow only when you understand the full cost.

**Visual description**
The split screen reorganises into a factor panel, then three jars.

**Animation sequence**
1. Seven factor chips fly in around the divider: `INTEREST RATE`, `INFLATION`, `RETURNS`, `TAX`, `WAGES`, `DEBT TERMS`, `ACCOUNT TYPE`.
2. ⚡ Sam's cash box transforms into a savings account card with a green `+4%/yr` tag; his real-value bar now stays level.
3. Dev's loan tag shows `rate 7%`; his real cost bar rises above zero.
4. Divider dissolves. Three jars rise: `EMERGENCY FUND` (blue, easy access), `LONG-TERM INVESTMENTS` (green, growing plant), `BORROWING` (red, with a price tag showing total cost). Each lights as named.

**Duration** ~40 s
**Transition** The three jars fold into a single dollar bill, the same one from the opening.

---

## CHAPTER 12 · FINAL LESSON (17:00 to 19:00)

### Scene 12.1 · The journey replayed (17:00 to 17:50)

**Narration**
> Let's go back to where we started. This dollar bill.
> It began as a promise people agreed to honour, like a stone at the bottom of the sea.
> It was a record of debt, pressed into clay. A coin stamped by a king. A receipt for gold in a goldsmith's vault.
> It was tied to gold, until it wasn't. Today it's mostly a number, created when banks lend, and destroyed when loans are repaid.
> And every year, quietly, it buys a little less.

**Visual description**
A single continuous morph chain, each beat synced to a narration bookmark, with the gold timeline running underneath and lighting each historical marker as it passes.

**Animation sequence**
1. Dollar bill fades in exactly as in Scene 1.1.
2. ⚡ Morph chain, one per phrase: bill → rai stone (with ownership ring) → clay tablet → Lydian coin → goldsmith receipt → gold bar with chain → chain snapping → phone balance → balance sheet T-account → shopping basket whose price tag ticks upward.
3. Camera pulls back slowly to show the full timeline from `3000 BCE` to `TODAY`, every marker lit.

**Duration** ~50 s
**Transition** Everything dims except the basket and the bill.

### Scene 12.2 · The lessons (17:50 to 18:25)

**Narration**
> So here's what to take with you.
> Money runs on trust.
> Most of it is created by banks, inside rules.
> Inflation is a slow, steady tax on money that sits still.
> And the only real protection is understanding.

**Visual description**
Four lessons, each with a returning icon from earlier in the film.

**Animation sequence**
1. Lessons appear one at a time, centre stage, each pushing the previous one up into a stack: rai stone icon + `MONEY RUNS ON TRUST`; bank icon + `BANKS CREATE MOST MONEY, WITHIN LIMITS`; shrinking note + `INFLATION ERODES IDLE CASH`; lightbulb + `UNDERSTANDING IS PROTECTION`.
2. ⚡ Each new lesson triggers a soft `Indicate` on its icon.

**Duration** ~35 s
**Transition** The stack fades to black.

### Scene 12.3 · The closing question (18:25 to 19:00)

**Narration**
> Now that you know how money works, will you look at yours the same way again?
> *(pause)*
> Money was never just paper. It's an agreement between all of us. The more you understand it, the better you can use it.
> In part two, we'll look at where that money should actually go. If you'd like to see it, subscribe, and I'll see you there.

**Visual description**
Black, the closing question, then a quiet end card.

**Animation sequence**
1. Gold text writes: **IF YOU UNDERSTAND HOW MONEY WORKS, WILL YOU LOOK AT YOUR MONEY THE SAME WAY AGAIN?** Hold 3 seconds in silence.
2. Closing line fades in smaller beneath it.
3. ⚡ The dollar bill from the opening drifts in one last time and settles behind the text at low opacity.
4. End card: a minimal outlined subscribe button pulses once (no brand logos), channel handle placeholder, and an empty frame on the right for a next-video card.

**Duration** ~35 s
**Transition** Fade to black.

---

## Fact check sheet

Every claim the narration states as fact, with the basis for it. Figures marked *illustrative* are teaching examples, not historical data.

| Chapter | Claim | Basis |
|---|---|---|
| 2 | Yap is in the Federated States of Micronesia; rai quarried on Palau (~400 km) | Standard ethnographic accounts |
| 2 | Largest rai ≈ 3.6 m across, several tonnes | Commonly cited museum and survey figures |
| 2 | Sunken stone story recorded by William Henry Furness III, 1910 | *The Island of Stone Money* (1910); popularised by Milton Friedman (1991) |
| 2 | Rai used mainly for major social and ceremonial exchanges | Ethnographic consensus; narration avoids implying daily use |
| 3 | No documented society ran mainly on internal barter | Caroline Humphrey (1985); David Graeber, *Debt* (2011). Narration keeps barter as real between strangers |
| 3 | Mesopotamian clay accounting, barley and silver as units of account | Uruk period records (c. 3500–3000 BCE); silver shekel as unit |
| 3 | Laws on loans and interest | Code of Hammurabi, c. 1754 BCE |
| 3 | First coins, Lydia, electrum, c. 630–600 BCE | Numismatic consensus |
| 5 | Sichuan iron coinage; private deposit receipts; state jiaozi from 1024 | Song dynasty monetary history (state monopoly established 1023, first issue 1024) |
| 5 | Later overissuance and paper money collapse | Southern Song huizi; Yuan and early Ming chao inflation |
| 6 | Charles I seized merchant gold at the Royal Mint, 1640 | English monetary history; prompted shift to goldsmith deposits |
| 6 | Bank of England founded 1694 to lend to government | Charter of 27 July 1694, £1.2m loan to William III's government |
| 7 | Bretton Woods, July 1944, 44 nations, $35/oz, convertibility for foreign official holders | IMF and US Treasury historical records |
| 7 | Nixon announcement Sunday 15 Aug 1971, "temporary" suspension | Federal Reserve History; the speech also included a wage and price freeze and import surcharge (omitted for focus) |
| 7 | Smithsonian Agreement Dec 1971; general float 1973; Jamaica Accords 1976 | IMF history |
| 8 | Loans create deposits | Bank of England Quarterly Bulletin 2014 Q1, *Money creation in the modern economy* |
| 8 | Repayment destroys money; constraints on lending | Same source; Basel III capital and liquidity rules |
| 9 | $10,000, 8%, 36 months → $313.36/mo, ≈$1,281 interest; month 1 interest $66.67 | Standard amortization formula *(illustrative loan)* |
| 10 | 2% over 10/20/35 yrs → $82.03 / $67.30 / $50.00 | $100 / 1.02^n |
| 10 | 2% target: Fed, ECB, BoE; others differ | Published central bank mandates |
| 11 | $10,000 at 3% inflation for 10 yrs → ≈$7,441 real | $10,000 / 1.03^10 *(illustrative)* |

---

## Production notes for the build phase

**Sync strategy.** Narration is split at every beat into short `with self.voiceover(...)` blocks, and animation run times inside each block are fractions of that clip's measured length, so visuals always fill the line they belong to. The Edge TTS service also returns word timings, so `<bookmark/>` tags work if you want to pin an event to an exact word later.

**Scene structure.** One `Scene` class per chapter (12 classes), each rendering independently, sharing a `style.py` (palette, fonts, sizes), a `characters.py` (the cast builder with expression switching), a `props.py` (bills, coins, vaults, phones, ledgers, maps), and a `timeline.py` for the running gold timeline. A `concat` step joins the 12 rendered files.

**Updaters.** Only waves (Ch 2), the money loop (Ch 9) and live counters use updaters, each driven by a `ValueTracker` and explicitly cleared before the scene's final transition.

**Camera.** All chapters inherit from `MovingCameraScene` via `VoiceoverScene`, so zooms and pans use `self.camera.frame.animate`.

**Assets.** Everything is drawn with Manim primitives, no external images. No real banknote artwork, logos or likenesses of real people: the dollar is a stylised vector, and the 1971 broadcast uses an anonymous silhouette.

**Narration count.** ~2,900 words. At GuyNeural +5% that lands close to 19 minutes once pauses and silent holds are added.
