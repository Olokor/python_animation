HOW A WAR IN IRAN MADE A NIGERIAN REFINERY RICH  -  MindScope, about 23 minutes, narrated by DEV_O

THE 23-MINUTE 3D VERSION
  180 of the 285 shots now happen inside 13 three.js worlds. Your recordings are unchanged (nothing new to record).
  The extra 7 minutes are 41 acted skits with AI voices: Tank (the refinery), Lola the analyst, Emeka the engineer,
  Mama T at her buka, dock workers, Sule the tanker driver, a family at home, traders on the exchange floor.
  Worlds: web/worlds_a.js  street (night and day, billboards, generator shop, bus stop), war-room table, bridge, globe/Africa
          web/worlds_b.js  Lekki refinery site (building, finished, cutaway column), Niger Delta, Mile 12 market, export dock,
                           office (wall screen), press hall, stock exchange, airport, family compound
  Screens and billboards in the worlds are painted from the script (board=...), so numbers stay in sync with your voice.

RUN IT
  Setup once:  Node.js (nodejs.org) + Google Chrome or Edge, then in this folder:  npm install
  Then:  python video.py film        (renders the 3D frames first with your graphics chip, then the film)
  3D frames are kept in work/bg3d. Each frame remembers which shot drew it, so frames left from the 3D test
  are redrawn automatically where the film changed. A stopped render continues where it left off.
  If the 3D render fails on your graphics driver:  python video.py film --soft
  Quick look before the full render:  node render3d.mjs --probe=0.6   (one 3D frame per shot)
  Length check without rendering:  python video.py times   (prints the length and the YouTube chapters)
  Skit voices use Edge TTS when online (about 160 new lines, made once and kept), or add --offline for Kokoro.
  Measured here with the offline voices: 22.9 minutes, 285 scenes. Edge voices land close to 23.

WHAT IS IN THIS FOLDER
  video.py        builds everything:  python video.py film      (the film; finished parts are kept if it stops)
                                       python video.py preview 0 90   (first 90 seconds only)
                                       python video.py short     (the 9:16 short from the cold open)
                                       python video.py times     (timeline, chapters, subtitles)
  script.py       every line, its picture and the words that trigger the drawings
  voice/          DEV_O's recordings, one clip per line (C0-01.flac ...) + words.json (time of every word)
  scenes_d1/2/3   the 2D drawings: Tank (the refinery), the pump, the gate, the Gulf map, all sets
  scenes_w.py     the 3D shots: paints the 3D frame, stands the cast at the anchors, adds stamps and corner numbers
  web/           the three.js worlds;  render3d.mjs renders them to frames
  thumb_war.py    the thumbnail:  python thumb_war.py
  Skit voices use Edge TTS (Nigerian, British, American voices) when online, or add --offline for Kokoro voices.
  Do not edit .py files while a render is running: that starts the picture again.

SOURCES (figures as of 21 December 2026)
  Refinery history, crude imports, regulator row, N739, ~800 dismissed, Iran strikes, Hormuz flows, Brent ~$119,
    exports 100k -> 214k b/d, 12 cargoes, Dangote quote: Citizen Digital, 27 Mar 2026
  H1 2026 profit $1.82B, 2025 loss $476M, jet fuel ~80k b/d to Europe, Europe's largest jet supplier: AllAfrica, 16 Sep 2026
  9-month profit $4.73B, revenue $22.48B vs $9.19B, net debt -> net cash, "The Iran war helped": OilPrice.com, 13 Oct 2026
  April record exports 341k b/d: Kpler.  700k b/d after Feb 2026 work: Oil & Gas Journal / EIA.
  Gate prices N774 -> 874 -> 995 -> 1,175 -> 1,075 -> 1,275: Leadership, Gazette NGR, Vanguard, Legit.ng (March 2026)
  Pump prices up ~65%: Reuters via Graphic Online.  N1,300 in places: AllAfrica, 10 Mar 2026
  Imports 60% -> ~20% of supply, union question: Semafor, 18 Sep 2026
  IPO: Semafor (14 Sep), AllAfrica (2 Dec), EWN (9 Dec), Gazette NGR, Aboki Forex (11 Dec close N530, stake 83.6%)
  Hormuz recovery ~17M b/d, Brent ~$86: Reuters via Khaleej Times, 17 Dec 2026.  Mines 1 Dec: Nation Thailand
  Record Q1 trade surplus, N8.8T March exports, urea to Brazil: BusinessDay
  Handled with care: the sabotage claim is shown as ALLEGED (the refinery's accusation). Both sides of the price
  question are given. Share figures end with "not investment advice".

UPLOAD SHEET
  Title: How a War in Iran Made a Nigerian Refinery Rich
  Titles for Test and compare: 1) How a War in Iran Made a Nigerian Refinery Rich
                               2) Why Your Petrol Went Up While Dangote's Refinery Got Rich
                               3) The War That Paid Africa's Biggest Refinery
  Audience: No, it's not made for kids.
  Tags: Dangote refinery, Dangote refinery profit, Dangote IPO, Strait of Hormuz, Iran war oil, Nigeria petrol price,
        fuel price Nigeria, Nigerian economy, Africa business, MindScope, jet fuel Europe, Aliko Dangote, oil price 2026,
        NGX, business documentary
  Pinned comment: Did the refinery protect Nigeria in this war, or profit from it? A or B, and why?

POSTING
* youtube
   * title: How a War in Iran Made a Nigerian Refinery Rich
   * description:
     In 2025, Africa's biggest refinery lost 476 million dollars. In the first nine months of 2026, it made 4.73 billion. In between, a war broke out in Iran and the Strait of Hormuz shut.

     This is how Dangote's refinery in Lekki went from fighting for crude to supplying Europe's planes, why Nigerians paid about two-thirds more for petrol, and what happens to the money now that the strait is opening again.

     Did the refinery protect Nigeria in this war, or profit from it? Tell us in the comments.

     (paste the chapter list from output/youtube chapters.txt here)

     Figures as of December 2026, from reporting by Reuters, Semafor, Kpler, the US EIA, OilPrice.com, BusinessDay, Vanguard, AllAfrica and the Nigerian Exchange. Not investment advice.
   * hashtags: #Dangote #Nigeria #Hormuz #AfricaBusiness #MindScope
* youtube shorts
   * description: A war in Iran. A refinery in Lagos. 4.73 billion dollars in nine months. Who paid? Full story on the channel.
   * hashtags: #Dangote #Nigeria #shorts #AfricaBusiness
* tiktok
   * description: A war in Iran made a Lagos refinery $4.73B. Nigerians paid ~65% more for petrol. Fair or not?
   * hashtags: #Dangote #Nigeria #Lagos #fuelprice #AfricaBusiness #MindScope
* instagram reels
   * description: A war in Iran. A refinery in Lekki.
     $4.73 billion profit in nine months, while petrol went up about two-thirds.
     Did it protect Nigeria, or profit from the war?
   * hashtags: #Dangote #Nigeria #Lagos #fuelprice #oilandgas #AfricaBusiness #MindScope
* facebook
   * description: When the Strait of Hormuz shut in 2026, Europe ran short of jet fuel and a refinery in Lekki became its biggest supplier. Nigerians paid more at the pump. Did the refinery protect Nigeria or profit from the war?
   * hashtags: #Dangote #Nigeria #AfricaBusiness
* linkedin
   * description: Dangote's refinery lost $476M in 2025 and earned $4.73B in the first nine months of 2026.
     The Hormuz shock turned a domestic import-substitution project into Europe's largest jet fuel supplier for a stretch.
     The lesson: capacity built before a crisis is worth most during it. The open question: what happens to margins in peace?
     Should a local refinery price below world benchmarks?
   * hashtags: #OilAndGas #Refining #Nigeria #EnergySecurity #Dangote
* x (twitter)
   * description: A war in Iran made a Lagos refinery $4.73B in nine months. Nigerians paid ~65% more for petrol. Protected or profited?
   * hashtags: #Dangote #Nigeria
