WHAT REALLY HAPPENED TO NOKIA AND BLACKBERRY  (MindScope)
About 27 minutes, 1920x1080, 30 fps, plus a 9:16 short and two thumbnails.

1. SET UP (once)
   Windows:
      - Python 3.10 or newer from python.org (tick "Add to PATH")
      - ffmpeg:  winget install Gyan.FFmpeg      then open a NEW terminal
      - in this folder:  pip install -r requirements.txt
   Debian / CuteFish:
      sudo apt install ffmpeg python3-venv python3-dev pkg-config libcairo2-dev gcc fontconfig
      python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
   The fonts are in the fonts folder and load by themselves.

2. TEST FIRST (a few minutes)
      python video.py preview
   Makes output/preview.mp4, the first 90 seconds. Watch it and listen to the voices.
   The very first run records all the voice lines with Edge TTS, so you need internet once.

3. RENDER EVERYTHING
      python video.py all
   Plug the laptop in and close heavy apps. The screen shows percent done and minutes left.
   Stopped, crashed or battery died? Run the same command again. Finished parts are kept.
   If the laptop gets too hot or slow:   python video.py all --workers 4

   You get, in the output folder:
      What Really Happened to Nokia and BlackBerry.mp4  and .srt
      What Really Happened to Nokia and BlackBerry - thumbnail.png
      Who Really Killed Nokia and BlackBerry.mp4  and .srt        (the short)
      Who Really Killed Nokia and BlackBerry - thumbnail.png
      youtube chapters.txt      exact chapter times from YOUR render

4. OTHER COMMANDS
      python video.py preview 600 660     any part, in seconds
      python video.py still 75.5          one frame as a picture
      python video.py short               only the short
      python video.py thumb               only the thumbnails
      python video.py voice               only record voices and print chapter times

5. CHANGE THINGS
      script.py   every spoken line. Words in w=[...] trigger the pictures, so keep them in the line.
      video.py    VOICES = the Edge TTS voices.  PRON = how names are pronounced.
                  Edge says a name wrong? Change its spelling in PRON and run again; only those lines are recorded again.
      Any change to the code makes the picture render again. Changing only a voice line re-records that line.

6. FACTS, AS OF 15 DECEMBER 2026
   Nokia Q3 2026 (net sales 5.154bn EUR, up 10%; AI and cloud sales up 123% in constant currency): Nokia release, Quartz, 22 Oct 2026
   Nvidia 1bn USD stake, then 93.5m of 166.4m shares sold Jul-Sep 2026: Nokia SEC filing; Investing.com; Fierce Network, Nov 2026
   BlackBerry quarter to 31 Aug 2026 (163.3m USD, up 26%; net income 33.9m; gross margin 77.8%): BlackBerry SEC filings, 24 Sep 2026
   QNX in more than 275m vehicles: BlackBerry annual report; Counterpoint Research
   Smartphone market Q3 2026 (Samsung 22.6%, Apple 22.4%; shipments down about a fifth): IDC, Counterpoint
   Nokia half of smartphones mid 2007, 27% by early 2011: Gartner via TIME; Harvard Business School case
   Billionth Nokia phone, an 1100, sold in Nigeria, 2005: Irish Times
   Nokia's weight in Finland: ETLA figures via Silicon Canals.  Peak value about 300bn EUR in 2000: Silicon Canals
   Fear inside Nokia (76 interviews) and the quotes: Vuori and Huy, Administrative Science Quarterly 2016; INSEAD Knowledge
   Early Nokia touchscreen prototype, 2004: press reports, so the film says "according to several reports"
   BlackBerry tolls, the Storm, the BBM plan, the Z10 and the quotes: The Globe and Mail, Sept 2013; book "Losing the Signal" (McNish, Silcoff)
   83bn USD peak, June 2008: The Scotsman; Bloomberg.  80m users, Dec 2012: TechRadar.  Z10 write-down 934m: ITPro
   October 2011 outage: AP, IEEE Spectrum, Globe and Mail.  Half of Nigerian smartphones, 2012: AP quoting company officials
   Microsoft deal 7.2bn and 7.6bn write-off: MakeUseOf, The Register, Business Insider.  HMD licence: Heise, ITP.net, MakeUseOf
   The bar chart of BlackBerry users and the share price line on screen are drawn to show the direction, not exact values.
   BlackBerry normally reports its next quarter in the second half of December. If new numbers are out before you post, update the 'ledger' lines in script.py.

POSTING
* youtube
   * title: What Really Happened to Nokia and BlackBerry
   * description:
     Nokia's one billionth phone was bought in Nigeria. BlackBerry was once worth 83 billion dollars. Today neither company makes a phone, and the iPhone is only part of the reason. Two old phones wake up in a drawer in a Lagos repair shop and want one answer: who replaced us?

     This is the story of a building where bad news was afraid to climb the stairs, a toll bridge that was too profitable to open, and the surprising place both companies live now. There is a fair chance you used one of them today.

     Your turn: who was worse, the company that hid the bad news or the one that could not give up its toll? Tell me below.

     CHAPTERS (paste the lines from output/youtube chapters.txt here)

     Figures as of December 2026, from company filings and reporting by The Globe and Mail, TIME, AP, INSEAD, IDC and Counterpoint. Characters and skits are fictional. This is education, not investment advice. Not affiliated with Nokia or BlackBerry.
   * hashtags: #Nokia #BlackBerry #BusinessDocumentary #TechHistory #MindScope
   * pinned comment: Who was worse: A) Nokia, who hid the bad news, or B) BlackBerry, who loved its toll? And which phone was yours?
* youtube shorts
   * title: Who Really Killed Nokia and BlackBerry
   * description: One hid the bad news. The other loved its toll. Who was worse, A or B?
   * hashtags: #shorts #Nokia #BlackBerry #business
* tiktok
   * description: Everyone blames the iPhone. The truth is more embarrassing. Who was worse, A or B?
   * hashtags: #nokia #blackberry #bbm #techhistory #naija #business
* instagram reels
   * description:
     Your first phone was probably one of these two.
     One hid the bad news. The other could not give up its toll.
     Who was worse, A or B? Tell me what your BBM name was too.
   * hashtags: #nokia #blackberry #bbm #throwback #nigeria #business #techhistory #mindscope
* facebook
   * description:
     Remember asking for someone's BB pin? Nokia sold its billionth phone here in Nigeria, and BlackBerry once had half of our smartphones. So what happened to them, and where are they now?
     What was your first phone?
   * hashtags: #Nokia #BlackBerry #Nigeria
* linkedin
   * description:
     Nokia did not lack engineers. Researchers who interviewed 76 people found that it lacked people willing to carry bad news upstairs.
     BlackBerry did not lack ideas. It had a plan to open BBM to every phone, and a fee worth about 800 million dollars a quarter that made the plan hard to sign.
     Two questions worth stealing: who around you is afraid to tell you the truth, and which toll are you protecting?
     Which of the two do you see more often at work?
   * hashtags: #Leadership #Strategy #Innovation #BusinessHistory
* x (twitter)
   * description: Nokia hid the bad news. BlackBerry loved its toll. Both are alive, profitable, and make no phones. Who made the worse mistake?
   * hashtags: #Nokia #BlackBerry
