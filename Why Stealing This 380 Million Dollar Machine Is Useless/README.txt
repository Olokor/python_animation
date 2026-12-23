WHY STEALING THIS 380 MILLION DOLLAR MACHINE IS USELESS  (MindScope)
About 10 minutes, 1920x1080, 30 fps, plus a 9:16 short (about 50 seconds) and two thumbnails.

1. SET UP (once)
   Windows:
      - Python 3.10 or newer from python.org (tick "Add to PATH")
      - ffmpeg:  winget install Gyan.FFmpeg      then open a NEW terminal
      - in this folder:  python -m pip install -r requirements.txt
   Debian / CuteFish:
      sudo apt install ffmpeg python3-venv python3-dev pkg-config libcairo2-dev gcc fontconfig
      python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
   The fonts are in the fonts folder and load by themselves.

2. TEST FIRST (a few minutes)
      python video.py preview
   Makes output/preview.mp4, the first 90 seconds. Watch it and listen to the voices.
   The first run records all the voice lines with Edge TTS, so you need internet once.

3. RENDER EVERYTHING
      python video.py all
   Plug the laptop in and close heavy apps. The screen shows percent done and minutes left.
   Stopped, crashed or battery died? Run the same command again. Finished parts are kept.
   If the laptop gets too hot or slow:   python video.py all --workers 4
   Do not edit the .py files while a render is unfinished. That starts the picture again.

   You get, in the output folder:
      Why Stealing This 380 Million Dollar Machine Is Useless.mp4  and .srt
      Why Stealing This 380 Million Dollar Machine Is Useless - thumbnail.png
      Would You Steal This Machine.mp4  and .srt        (the short)
      Would You Steal This Machine - thumbnail.png
      youtube chapters.txt      exact chapter times from YOUR render

4. OTHER COMMANDS
      python video.py preview 300 360     any part, in seconds
      python video.py still 75.5          one frame as a picture
      python video.py short               only the short
      python video.py thumb               only the thumbnails
      python video.py voice               only record voices and print chapter times

5. CHANGE THINGS
      script.py   every spoken line. Words in the [...] list trigger the pictures, so keep them in the line.
      video.py    VOICES = the Edge TTS voices.  PRON = how names are pronounced.

6. FACTS, AS OF 16 DECEMBER 2026
   The three thieves, their jokes, the bucket and the machine's voice are invented. Everything the narrator states is from these sources:
   Price about 380m USD, about 150 tonnes, 250 crates, 250 engineers, six months (High NA model): Tom's Hardware, Data Center Knowledge, 2024
   25 elephants = 150 tonnes at 6 tonnes each (own sum).  42 years = 250 engineers x 6 months / 3 people (own sum, not a real schedule)
   Remote shut-off: Bloomberg, 21 May 2024, citing unnamed people; The Register (ASML declined to comment on it)
   Tin drops at 70 m/s (about 250 km/h), 50,000 a second: ASML.  About 220,000 C, 30 to 40 times the sun's surface, laser over 10 tonnes with 450,000 parts: TRUMPF
   Mirrors up to 1 metre, smooth to tens of picometres: ASML.  As wide as Nigeria (about 1,200 km) that is roughly 0.05 mm, about one hair (own sum)
   Zeiss as only source and as a limit on output; 5,100 suppliers; 4.7bn EUR research in 2025: ASML 2025 annual report; Silicon Canals
   8,942 EUR a minute = 4.7bn / 525,600 minutes (own sum)
   A few nanometres of dirt can ruin the collector mirror: ASML, profile of Antoine Kempen
   1984 shed, 47 people, 17 unsold steppers, oil, pumps in a container, "old car shop": ASML; Tom's Hardware; The Chip Letter; "ASML's Architects" (Raaijmakers)
   30 million guilders and Henk Bodt: ASML, "Three leaders in ASML history"
   Kinoshita 1986: his own history paper (2005); ASML, "Making EUV".  Prototype 2001, first commercial chips 2019: Reuters
   Intel 15%, TSMC 5%, Samsung 3%, and 1.38bn EUR for research, 2012: ASML filings at the SEC
   XTAL: ASML press release, 4 May 2019.  Rotterdam sentence: Reuters, Bloomberg, 10 July 2025
   Shenzhen prototype: Reuters, December 2025, citing unnamed people. No independent check has been published, so the film says "according to Reuters"
   15 W light source claim and expert doubts: The Korea Herald, 21 October 2026
   Record 11.7bn EUR quarter, supply short in 2027 and 2028: ASML, 14 October 2026
   The original transcript names the wrong first boss in one place. ASML's first chief was Gjalt Smit. This film does not repeat that.
   ASML reports its next quarter in January 2027. If new numbers are out before you post, update the 'queue' lines in script.py.

POSTING
* youtube
   * title: Why Stealing This $380 Million Machine Is Useless
   * description:
     Three thieves pull off the perfect robbery. 250 crates, 150 tonnes, 380 million dollars. They switch the machine on, and it says no.

     This is the story of the machines that print the world's most advanced chips, the one Dutch company that builds them, and the people who really tried to take its secrets. There is a drop of tin that lives for an instant, a mirror so smooth that, stretched as wide as Nigeria, its bumps would be one hair thick, and a bucket from 1984 that explains everything.

     Your turn: if your country was locked out of this machine, would you want it to copy one? Is that catching up, or stealing?

     CHAPTERS (paste the lines from output/youtube chapters.txt here)

     Figures as of December 2026, from ASML filings and reporting by Reuters, Bloomberg, The Korea Herald and Tom's Hardware. The thieves and skits are fictional. This is education, not investment advice. Not affiliated with ASML.
   * hashtags: #ASML #Semiconductors #AI #BusinessDocumentary #MindScope
   * pinned comment: Locked out of the machine. Would you copy it? A) Yes, that is catching up. B) No, that is stealing.
* youtube shorts
   * title: Would You Steal This Machine?
   * description: It costs 380 million dollars, and a thief could do nothing with it. Would you copy it? A or B?
   * hashtags: #shorts #ASML #chips #AI
* tiktok
   * description: You could steal this 380 million dollar machine tonight. It would still say no. Would you copy it, A or B?
   * hashtags: #asml #chips #ai #techtok #business #naija
* instagram reels
   * description:
     A 380 million dollar machine that is useless to thieves.
     The real secret is like your grandmother's jollof. It is not on the paper.
     Copying it: catching up, or stealing?
   * hashtags: #asml #semiconductors #ai #technology #business #jollof #documentary #mindscope
* facebook
   * description:
     Ask your grandmother for her jollof recipe and the important part will be missing. The most advanced machine on Earth has the same problem, and that is why stealing it does not help.
     If your country was locked out, should it copy one?
   * hashtags: #Technology #AI #Nigeria
* linkedin
   * description:
     ASML could not afford to build everything itself, so it spent 40 years learning to make other companies' parts work together. That weakness is now very hard to copy.
     A thief could take the machine. Files have been taken. People can be hired. The forty years cannot.
     What does your company know that is written down nowhere?
   * hashtags: #Strategy #Semiconductors #Innovation #SupplyChain
* x (twitter)
   * description: You can steal the machine. You can steal the files. You cannot steal a wet Tuesday in 1984. Why nobody has copied ASML yet.
   * hashtags: #ASML #AI
