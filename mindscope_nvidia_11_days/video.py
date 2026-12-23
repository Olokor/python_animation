"""
MINDSCOPE - "NVIDIA TRIED LIFE WITHOUT JENSEN HUANG. IT LASTED 11 DAYS."   (about 15 min, 1920x1080)
FINGERPRINT: seed 233067234 | entry: a one-page filing at dawn | lens: the money (what the market says a person is worth) |
structure: calendar spine (DAY 0 -> DAY 11 -> DAY 22) with a flashback to 1993 |
comparison worlds: a group chat with one admin, a stadium of students doing sums, an orchard someone else planted,
a football club with no substitute | skit cast: tired night-shift traders, a confused intern, a worried saver |
ending: callback to the empty chair.
Figures as of 8 December 2026 (SEC 8-K, Nvidia results, TechCrunch, CNBC, AP, CBS, Bloomberg, FT via Reuters, Trefis, State Street).

Real people appear only as caricatures with name labels and NEVER speak. Skit lines belong to generic characters.

Usage:  python video.py all        (voices -> render -> sound mix -> nvidia_11_days.mp4 + .srt)
        python video.py audition   (try narrator voices in ./audition)
        python video.py stills | render | mix | chapters
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import engine as E
from engine import *
from toolkit import *

VOICES = {'NAR': ('en-US-ChristopherNeural', '+0%', '+0Hz'),
          'TRADER_A': ('en-US-EricNeural', '+0%', '+0Hz'), 'TRADER_B': ('en-US-MichelleNeural', '+0%', '+0Hz'),
          'INTERN': ('en-US-SteffanNeural', '+4%', '+0Hz'), 'ANALYST': ('en-US-AriaNeural', '+0%', '+0Hz'),
          'SAVER': ('en-AU-WilliamNeural', '+0%', '+0Hz'), 'ENGINEER': ('en-US-RogerNeural', '+0%', '+0Hz'),
          'ACCOUNTANT': ('en-GB-SoniaNeural', '+0%', '+0Hz')}
NAR_CANDIDATES = [('en-US-ChristopherNeural', '+0%', '+0Hz'), ('en-US-GuyNeural', '+0%', '+0Hz'),
                  ('en-US-EricNeural', '-4%', '+0Hz'), ('en-GB-RyanNeural', '+0%', '+0Hz')]

# ------------------------------------------------------------------ the numbers (checked; on-screen values come from here)
PEAK_T, DEC4_T = 5.88, 3.35                       # market value, $ trillions (Oct peak / Dec 4 close)
DROP_B = 855                                      # $bn lost Nov 6 -> Nov 12 (as much as 19%)
STAFF = 42000
PER_STAFF_M = DROP_B * 1e9 / STAFF / 1e6          # ~20.4
W_SPY = 0.085                                     # Nvidia weight in the biggest S&P 500 fund, Oct 2026
SLICE = 10000 * W_SPY                             # $850
HIT = SLICE * 0.19                                # ~$162
REV, EST, NEXTQ = 115.8, 109.1, 130               # $bn
PER_DAY = REV / 91                                # quarter Jul 27 - Oct 25 = 91 days -> ~1.27
PER_HOUR_M = PER_DAY * 1000 / 24                  # ~53
DC = 107.6
DC_SHARE = DC / REV                               # ~0.93
GONE_T = PEAK_T - DEC4_T                          # ~2.53
PER_PERSON = GONE_T * 1e12 / 8.2e9                # ~$308 per person on Earth
NVDA_FALL, XLK_FALL = 37.0, 13.7                  # % Aug 31 -> Dec 4 (Trefis)

L = [
    # ------------------------------------------------------------ COLD OPEN
    ('o1', 'NAR', "Thursday, November 12, 2026. Before the market opens, a short filing lands on the SEC website.",
     "Thursday, November twelfth, twenty twenty-six. Before the market opens, a short filing lands on the S E C website.", 0.3),
    ('o2', 'NAR', "The most valuable chip company on Earth now has no founder in charge, a finance chief as its boss, and a board chair it appointed that same day.", None, 0.3),
    ('o3', 'NAR', "For thirty-three years, Nvidia had one chief executive. Within a week, investors had wiped as much as eight hundred and fifty-five billion dollars off its value.", None, 0.3),
    ('o4', 'NAR', "Eleven days later, the man was back.", None, 0.5),
    ('o5', 'TRADER_A', "Did the boss of a four trillion dollar company just leave?", None, 0.15),
    ('o6', 'TRADER_B', "And the person who runs the spreadsheets is in charge now.", None, 0.15),
    ('o7', 'TRADER_A', "So who makes the big bets?", None, 0.15),
    ('o8', 'TRADER_B', "Nobody, yet. That's what the market is pricing.", None, 0.4),
    ('o9', 'NAR', "This is the story of those eleven days. Not the gossip. The money. Because they answered a question most companies never have to ask out loud.", None, 0.2),
    ('o10', 'NAR', "What is one person worth?", None, 0.8),

    # ------------------------------------------------------------ CH1 DAY 0
    ('ch1', 'CARD', 'DAY 0: THE EMPTY CHAIR', None, 0),
    ('a1', 'NAR', "The filing was barely a page. Jensen Huang had resigned as president, chief executive, and member of the board, effective immediately.", None, 0.25),
    ('a2', 'NAR', "Colette Kress, the finance chief since 2013, became interim CEO, and kept her finance job too. Harvey Jones became the board's first ever chair.",
     "Colette Kress, the finance chief since twenty thirteen, became interim C E O, and kept her finance job too. Harvey Jones became the board's first ever chair.", 0.25),
    ('a3', 'NAR', "First ever. A company worth trillions had gone thirty-three years without one.", None, 0.4),
    ('a4', 'NAR', "The trigger came from news reports. US intelligence reportedly believed that Alice Huang, an executive at a Singapore chip buyer called Megaspeed, with whom he'd had a relationship, was working for China's spy agency. She is no relation.",
     "The trigger came from news reports. U S intelligence reportedly believed that Alice Huang, an executive at a Singapore chip buyer called Megaspeed, with whom he'd had a relationship, was working for China's spy agency. She is no relation.", 0.25),
    ('a5', 'NAR', "China denied the spying claims. Huang later told Congress he didn't know, and that the government never warned him. Then came reports of a second affair, with an Nvidia executive who reported to him.", None, 0.25),
    ('a6', 'NAR', "The board moved within days. And one question hung over the trading floors.", None, 0.2),
    ('a7', 'INTERN', "So who's my boss's boss's boss now?", None, 0.15),
    ('a8', 'ANALYST', "The finance chief.", None, 0.15),
    ('a9', 'INTERN', "And who's the finance chief's boss?", None, 0.15),
    ('a10', 'ANALYST', "Also the finance chief.", None, 0.6),

    # ------------------------------------------------------------ CH2 1993
    ('ch2', 'CARD', '1993: THIRTY DAYS FROM BROKE', None, 0),
    ('b1', 'NAR', "To see how one resignation could move eight hundred billion dollars, rewind to April 1993. Three engineers sketch a graphics chip company in a roadside diner in San Jose. Huang, aged thirty, becomes the boss.",
     "To see how one resignation could move eight hundred billion dollars, rewind to April nineteen ninety-three. Three engineers sketch a graphics chip company in a roadside diner in San Jose. Huang, aged thirty, becomes the boss.", 0.25),
    ('b2', 'NAR', "Their first chip draws 3D pictures out of curved surfaces. Then Microsoft picks triangles as the standard for PC games. Nvidia has built the right answer to the wrong question.",
     "Their first chip draws three D pictures out of curved surfaces. Then Microsoft picks triangles as the standard for P C games. Nvidia has built the right answer to the wrong question.", 0.25),
    ('b3', 'NAR', "Worse, its biggest customer, Sega, is paying for a games console chip built the same doomed way. Huang tells Sega the design won't work, and that it should find another partner.", None, 0.25),
    ('b4', 'NAR', "Then he asks Sega to invest the money anyway. Sega puts in five million dollars. It keeps the lights on.", None, 0.25),
    ('b5', 'NAR', "For years, Huang reminds staff that the company is always thirty days from going out of business.", None, 0.2),
    ('b6', 'ENGINEER', "How long have we got?", None, 0.15),
    ('b7', 'ACCOUNTANT', "About a month.", None, 0.15),
    ('b8', 'ENGINEER', "That's what you said last month.", None, 0.15),
    ('b9', 'ACCOUNTANT', "It's what I say every month.", None, 0.5),
    ('b10', 'NAR', "In 1997, a new chip sells about a million units in four months. Nvidia survives, then rules gaming graphics.",
     "In nineteen ninety-seven, a new chip sells about a million units in four months. Nvidia survives, then rules gaming graphics.", 0.25),
    ('b11', 'NAR', "Then, in 2006, comes the bet that matters most. It's called CUDA. Software that lets anyone use a graphics chip for ordinary maths.",
     "Then, in two thousand six, comes the bet that matters most. It's called CUDA. Software that lets anyone use a graphics chip for ordinary maths.", 0.2),
    ('b12', 'NAR', "Think of a normal processor as one brilliant professor, solving hard problems one at a time. A graphics chip is a stadium full of students, each doing one easy sum, all at once.", None, 0.2),
    ('b13', 'NAR', "For years, almost nobody pays for it. Then, in 2012, a University of Toronto team wins an image recognition contest by a mile, with a neural network trained on two Nvidia gaming cards.",
     "For years, almost nobody pays for it. Then, in twenty twelve, a University of Toronto team wins an image recognition contest by a mile, with a neural network trained on two Nvidia gaming cards.", 0.25),
    ('b14', 'NAR', "Modern A I is mostly sums like those, trillions of them. The stadium was already built, and Nvidia owned it.", None, 0.25),
    ('b15', 'NAR', "Notice the pattern. The bets that made Nvidia are the kind a careful spreadsheet rejects. And for thirty-three years, one man kept approving them.", None, 0.6),

    # ------------------------------------------------------------ CH3 ONE BOX
    ('ch3', 'CARD', 'THE ORG CHART WITH ONE BOX', None, 0),
    ('c1', 'NAR', "Most giant companies look like a pyramid. Layers of managers, a clear number two, a successor being trained.", None, 0.25),
    ('c2', 'NAR', "Huang built something flatter. By his own count in interviews, around sixty people reported straight to him. No chief operating officer. No successor named in public.", None, 0.25),
    ('c3', 'NAR', "Investors call this key person risk. When too much of a company's judgement lives in one head, you can't value the company without asking what happens if that head walks out.", None, 0.25),
    ('c4', 'NAR', "Picture a group chat with fifty thousand members, and exactly one admin.", None, 0.2),
    ('c5', 'TRADER_A', "Can anyone else add people?", None, 0.12),
    ('c6', 'TRADER_B', "No.", None, 0.12),
    ('c7', 'TRADER_A', "Pin a message? Remove the spam?", None, 0.12),
    ('c8', 'TRADER_B', "We wait for him to come back online.", None, 0.5),
    ('c9', 'NAR', "Now the maths. A share price is a guess about all the profits a company will ever make, added up and squeezed into today's money.", None, 0.2),
    ('c10', 'NAR', "So if investors decide a company without its founder will earn fifteen percent less over the years, its value falls about fifteen percent today. Even if it sells exactly the same number of chips this week.", None, 0.25),
    ('c11', 'NAR', "On November twelfth, the market had to turn a person into a percentage.", None, 0.6),

    # ------------------------------------------------------------ CH4 DAYS 1-5
    ('ch4', 'CARD', 'DAYS 1 TO 5: A PRICE ON A PERSON', None, 0),
    ('d1', 'NAR', "It did it fast. Nvidia's shares fell nearly twelve percent that Thursday morning, and as much as nineteen percent from the previous Friday.", None, 0.25),
    ('d2', 'NAR', "Nineteen percent of roughly four and a half trillion dollars. That's more than eight hundred and fifty-five billion dollars of value, gone in a week.", None, 0.25),
    ('d3', 'NAR', "Share that loss across Nvidia's forty-two thousand employees, and it's about twenty million dollars each.", None, 0.25),
    ('d4', 'NAR', "Prediction markets moved too. The odds that Nvidia would name a permanent boss by New Year fell from forty-five percent to under twenty, in a single day.", None, 0.25),
    ('d5', 'NAR', "And you didn't need to own Nvidia shares to feel it. In October, Nvidia was about eight and a half percent of the biggest S&P 500 fund.",
     "And you didn't need to own Nvidia shares to feel it. In October, Nvidia was about eight and a half percent of the biggest S and P five hundred fund.", 0.25),
    ('d6', 'NAR', "Put ten thousand dollars in that fund, and about eight hundred and fifty of it sits in one company. A nineteen percent drop in that slice takes roughly a hundred and sixty dollars off your total.", None, 0.25),
    ('d7', 'SAVER', "My retirement fund dropped because of one man's private life?", None, 0.15),
    ('d8', 'ANALYST', "Your retirement fund is about one twelfth Nvidia.", None, 0.15),
    ('d9', 'SAVER', "I thought I was diversified.", None, 0.15),
    ('d10', 'ANALYST', "You are. Just not evenly.", None, 0.4),
    ('d11', 'NAR', "To be fair to the market, it wasn't only pricing an empty chair. It was pricing national security questions too, and whether Washington would make it harder to sell chips abroad. A person and a policy, tangled together.", None, 0.6),

    # ------------------------------------------------------------ CH5 DAY 5 (Nov 17)
    ('ch5', 'CARD', 'DAY 5: THE NUMBERS WITHOUT HIM', None, 0),
    ('e1', 'NAR', "Tuesday, November seventeenth. For the first time in its history, Nvidia reports results without Jensen Huang. Kress reads them as chief executive.", None, 0.25),
    ('e2', 'NAR', "Revenue for the quarter: one hundred and fifteen point eight billion dollars. Analysts expected about a hundred and nine. Sales more than doubled in a year.", None, 0.25),
    ('e3', 'NAR', "That's about one point two seven billion dollars a day. Fifty-three million dollars every hour, including the hours everyone was asleep.", None, 0.25),
    ('e4', 'NAR', "And ninety-three cents of every dollar came from data centres, the warehouses of chips that train and run A I.", None, 0.25),
    ('e5', 'NAR', "She forecast about a hundred and thirty billion for the next quarter, and raised the growth forecast for next year from seventy percent to seventy-five. The stock rose more than four percent after hours.", None, 0.25),
    ('e6', 'NAR', "On the same call, the new chair said the company, quote, does not intend to reinstate Jensen as CEO. Reporters noticed Kress never said Huang's name.",
     "On the same call, the new chair said the company, quote, does not intend to reinstate Jensen as C E O. Reporters noticed Kress never said Huang's name.", 0.4),
    ('e7', 'TRADER_A', "Record quarter.", None, 0.12),
    ('e8', 'TRADER_B', "Stock up four percent.", None, 0.12),
    ('e9', 'TRADER_A', "So the founder didn't matter?", None, 0.15),
    ('e10', 'TRADER_B', "Ask me again in three years.", None, 0.4),
    ('e11', 'NAR', "She has a point. Those chips were designed years earlier, and ordered months ago. A quarter like this is an orchard harvest. The fruit is real, but somebody else planted the trees. It tells you nothing about what gets planted next.", None, 0.6),

    # ------------------------------------------------------------ CH6 DAY 11
    ('ch6', 'CARD', 'DAY 11: THE U-TURN', None, 0),
    ('f1', 'NAR', "Outside the boardroom, the pressure was building the other way. An internal post asking the board to listen to staff drew more than sixteen hundred comments, many calling for Huang's return.", None, 0.25),
    ('f2', 'NAR', "Two big investors asked the board to keep a return on the table. And President Trump publicly urged the board, again and again, to bring him back.", None, 0.25),
    ('f3', 'NAR', "The board looked outside too. The Financial Times reported it approached Rene Haas, the boss of chip designer Arm, who once spent seven years at Nvidia.", None, 0.25),
    ('f4', 'NAR', "Monday, November twenty-third. Eleven days after the resignation, the board voted unanimously to make Huang president and chief executive again. Kress went back to being finance chief.", None, 0.25),
    ('f5', 'NAR', "Six days after the chair said it did not intend to do exactly that.", None, 0.3),
    ('f6', 'INTERN', "So my boss's boss's boss is...", None, 0.12),
    ('f7', 'ANALYST', "The founder. Again.", None, 0.12),
    ('f8', 'INTERN', "Should I update the org chart?", None, 0.12),
    ('f9', 'ANALYST', "Use a pencil.", None, 0.4),
    ('f10', 'NAR', "Investors cheered. Nvidia gained close to a trillion dollars of value after the return. And Arm reportedly gave Haas a pay package worth hundreds of millions, to make sure he stayed put.", None, 0.25),
    ('f11', 'NAR', "So here's the price tag the market wrote. About eight hundred and fifty billion dollars gone when he left. Close to a trillion back when he returned. Other news moved the stock too. But the size of those swings is the answer.", None, 0.25),
    ('f12', 'NAR', "For a few weeks, one person was priced like one of the most valuable things on Earth.", None, 0.7),

    # ------------------------------------------------------------ CH7 DAY 22
    ('ch7', 'CARD', 'DAY 22: THE BILL COMES BACK', None, 0),
    ('g1', 'NAR', "A founder who returns brings everything attached to him. Including the questions.", None, 0.25),
    ('g2', 'NAR', "On December first, Huang spent about twelve hours behind closed doors with House committees. Two days later, he testified in public to the Senate Banking Committee, about export controls, chips that may have reached China, and Megaspeed.", None, 0.25),
    ('g3', 'NAR', "He said Nvidia had complied with all US export laws. Several lawmakers left angry, and promised more hearings.",
     "He said Nvidia had complied with all U S export laws. Several lawmakers left angry, and promised more hearings.", 0.25),
    ('g4', 'NAR', "Friday, December fourth. A news report said Nvidia would miss the deadline for its quarterly filing with the SEC. That evening, the company confirmed it, and said it expects to file by December ninth.",
     "Friday, December fourth. A news report said Nvidia would miss the deadline for its quarterly filing with the S E C. That evening, the company confirmed it, and said it expects to file by December ninth.", 0.25),
    ('g5', 'NAR', "The shares fell almost eight percent that day, to a hundred and thirty-eight dollars and eighty-one cents. About forty-two percent below the October record.", None, 0.25),
    ('g6', 'NAR', "From a peak near five point eight eight trillion dollars, to about three point three five. Around two and a half trillion dollars gone in seven weeks. That's roughly three hundred dollars for every person on the planet.", None, 0.25),
    ('g7', 'NAR', "Fairness check. A chill over A I spending hit the whole sector. But from the end of August to December fourth, the big tech fund fell about fourteen percent. Nvidia fell thirty-seven. More than twice as far.", None, 0.25),
    ('g8', 'TRADER_B', "So he came back, and the stock still fell.", None, 0.12),
    ('g9', 'TRADER_A', "He came back with his calendar.", None, 0.12),
    ('g10', 'TRADER_B', "What's in it?", None, 0.12),
    ('g11', 'TRADER_A', "Hearings.", None, 0.4),
    ('g12', 'NAR', "That's the other side of key person risk. When one person is the plan, that person's problems become the company's problems. In the chair, or out of it.", None, 0.6),

    # ------------------------------------------------------------ CH8 OTHER CHAIRS
    ('ch8', 'CARD', 'THE OTHER EMPTY CHAIRS', None, 0),
    ('h1', 'NAR', "Nvidia isn't the first giant to lose its leader to a scandal. It's the first one this big.", None, 0.25),
    ('h2', 'NAR', "August 2010. HP's chief executive, Mark Hurd, resigns after an internal investigation, linked to his relationship with a contractor, finds inaccurate expense reports.",
     "August twenty ten. H P's chief executive, Mark Hurd, resigns after an internal investigation, linked to his relationship with a contractor, finds inaccurate expense reports.", 0.25),
    ('h3', 'NAR', "June 2018. Intel's chief executive, Brian Krzanich, resigns over a past consensual relationship with an employee. The finance chief, Bob Swan, steps in as interim boss, and later gets the job for good.",
     "June twenty eighteen. Intel's chief executive, Brian Krzanich, resigns over a past consensual relationship with an employee. The finance chief, Bob Swan, steps in as interim boss, and later gets the job for good.", 0.25),
    ('h4', 'NAR', "Under him, Intel's next manufacturing step keeps slipping. In 2021, the board hands the job to an engineer, Pat Gelsinger.",
     "Under him, Intel's next manufacturing step keeps slipping. In twenty twenty-one, the board hands the job to an engineer, Pat Gelsinger.", 0.25),
    ('h5', 'NAR', "And then there's Apple, which lost Steve Jobs twice. In 1985 he was pushed out. Twelve years later, Apple was close to running out of cash, and brought him back.",
     "And then there's Apple, which lost Steve Jobs twice. In nineteen eighty-five he was pushed out. Twelve years later, Apple was close to running out of cash, and brought him back.", 0.25),
    ('h6', 'NAR', "In 2011, Jobs picked his own successor: Tim Cook, who had run Apple's operations for years. Apple was worth about three hundred and fifty billion dollars then. This November, about five trillion.",
     "In twenty eleven, Jobs picked his own successor: Tim Cook, who had run Apple's operations for years. Apple was worth about three hundred and fifty billion dollars then. This November, about five trillion.", 0.25),
    ('h7', 'NAR', "The lesson isn't that founders can't be replaced. It's that the handover has to be built in advance.", None, 0.2),
    ('h8', 'NAR', "Think of a football club where one player is the captain, the coach, and the penalty taker. Losing him for a match is survivable. Losing him with nobody on the bench is how seasons end.", None, 0.6),

    # ------------------------------------------------------------ CH9 ANSWER
    ('ch9', 'CARD', 'SO, WHAT IS ONE PERSON WORTH?', None, 0),
    ('i1', 'NAR', "Back to that Thursday morning, and the empty chair.", None, 0.25),
    ('i2', 'NAR', "Run day to day, Nvidia without Huang did fine. A record quarter. A bigger forecast. Forty-two thousand people kept shipping chips.", None, 0.25),
    ('i3', 'NAR', "But the market was never really pricing this quarter's chips. It was pricing the next big decision. Who signs off on the next CUDA, the bet that earns almost nothing for six years, and then changes everything?", None, 0.25),
    ('i4', 'NAR', "For eleven days, the honest answer was: nobody knows. And not knowing cost hundreds of billions of dollars.", None, 0.25),
    ('i5', 'NAR', "Today the founder is back, the board has its first chair, the investigations are still open, and there is still no successor anyone has named.", None, 0.3),
    ('i6', 'NAR', "The chair is full again. The question it raised is still empty.", None, 2.0),
]

SH = Show(HERE, L, VOICES, 'nvidia_11_days.mp4', card_len=1.6, part_label='MINDSCOPE')
at, T, SPK = SH.at, SH.T, SH.SPK
sfx = SH.sfx
talk = lambda s: SH.talk(s, E.TNOW)


def during(i, pad=0.2): return T[i][0] - pad <= E.TNOW <= T[i][1] + pad


def ap(t0, d=0.45): return appear(E.TNOW, t0, d)


def _label(s, t0, hold=3.0):
    k = ease((E.TNOW - t0) / 0.5) * (1 - smooth((E.TNOW - t0 - hold) / 0.4))
    lower_label(_C[0], s, k)


_C = [None]

# ------------------------------------------------------------------ cast (identity from 1-2 features; real people never speak)
GREEN = rgb('#76b900')
JENSEN = dict(skin='#e6c29c', shirt='#151515', jacket='#2e2e33', hair='#3a3a3a', style='short', pants='#1b1b1e')
KRESS = dict(skin='#f2d2b6', shirt='#ece6da', jacket='#34436a', hair='#d8b06a', style='bob', pants='#2b2f3a')
JONES = dict(skin='#f0cfb0', shirt='#f2f2f2', jacket='#2b2f3a', tie='#7a1f2b', hair='#e8e8e8', style='bald')
HAAS = dict(skin='#e8c6a2', shirt='#dfe6ee', jacket='#3a3f4a', hair='#7a6a5a', style='bald', glasses=True)
TRADER_A = dict(skin='#c98e62', shirt='#5b7fa8', tie='#f2b632', hair='#2a1d16', style='short')
TRADER_B = dict(skin='#f1c7a3', shirt='#8a3b4c', hair='#6b3a1e', style='long')
INTERN = dict(skin='#8d5a3b', shirt='#e1a33a', hair='#1b120d', style='curly')
ANALYST = dict(skin='#f3d5bd', shirt='#2e7d5b', hair='#1b120d', style='bun', glasses=True)
SAVER = dict(skin='#d9a77f', shirt='#9a6b3f', hair='#8a8a8a', style='bald', glasses=True)
ENGINEER = dict(skin='#e8c09a', shirt='#4f7cac', hair='#2a1d16', style='wild')
ACCOUNTANT = dict(skin='#f0cba6', shirt='#6b5b95', hair='#3a2a1a', style='bob', glasses=True)


def who(c, look, x, y, s=1.0, spk=None, seed=0.3, **kw):
    kw.setdefault('mouth', talk(spk) if spk else 0.0)
    kw.setdefault('blink', blinking(E.TNOW, seed))
    if spk and SH.speaking(spk, E.TNOW): kw.setdefault('armR', 0.9 + 0.3 * math.sin(E.TNOW * 5))
    d = dict(look); d.update(kw)
    person(c, x, y, s, **d)


# ------------------------------------------------------------------ set helpers
def room(c, top, bot, floor, fy=760, depth=0.7):
    cam(c, depth); vgrad(c, -500, -400, W + 1000, H + 800, rgb(top), rgb(bot)); cam(c, 1.0)
    c.rectangle(-500, fy, W + 1000, 800); fill(c, rgb(floor))


def monitor(c, x, y, w, h, a=1.0):
    rr(c, x, y, w, h, 12); fs(c, rgb('#1c1f26'), 6, a); c.rectangle(x + 14, y + 14, w - 28, h - 28); fill(c, rgb('#0b1016'), a)
    c.rectangle(x + w / 2 - 14, y + h, 28, 40); fill(c, rgb('#2a2d34'), a)


def chart_line(c, x, y, w, h, vals, k, col, lw=6, lo=None, hi=None):
    lo = min(vals) if lo is None else lo; hi = max(vals) if hi is None else hi
    n = max(2, int(len(vals) * clamp(k)))
    c.move_to(x, y + h - (vals[0] - lo) / (hi - lo) * h)
    for i in range(1, n): c.line_to(x + w * i / (len(vals) - 1), y + h - (vals[i] - lo) / (hi - lo) * h)
    c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()


def chair(c, x, y, s=1.0, col='#3a2a22', a=1.0, glow_k=0.0):
    if glow_k > 0: glow(c, x, y - 170 * s, 300 * s, rgb('#ffe2a6'), 0.45 * glow_k)
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -70, -330, 140, 220, 28); fs(c, rgb(col), 6, a)
    rr(c, -80, -130, 160, 40, 12); fs(c, rgb(col), 6, a)
    line(c, -55, -90, -60, 0, 10, INK, a); line(c, 55, -90, 60, 0, 10, INK, a)
    c.restore()


def board_txt(c, s, x, y, size, col=(1, 1, 1), a=1.0, align='c', maxw=None):
    if a > 0: text(c, s, x, y, size, col, font='Patrick Hand', bold=False, a=a, align=align, maxw=maxw)


def whiteboard(c, x, y, w, h):
    rr(c, x - 14, y - 14, w + 28, h + 28, 10); fs(c, rgb('#8a8f98'), 6); c.rectangle(x, y, w, h); fill(c, rgb('#f6f5f1'))


def mark(c, s, x, y, size, col=INK, a=1.0, align='c', maxw=None):
    if a > 0: text(c, s, x, y, size, col, font='Caveat', bold=True, a=a, align=align, maxw=maxw)


def keys(frames):
    """camera keys: cut through `frames` one per line; frames may be a dict speaker -> frame (skits)"""
    def f(a, b):
        out = []; j = 0
        for i, sp, *_ in L:
            s0 = T[i][0]
            if sp == 'CARD' or s0 < a - 0.01 or s0 >= b: continue
            fr = frames.get(sp, frames.get('*')) if isinstance(frames, dict) else frames[j % len(frames)]
            if isinstance(fr, list): fr = fr[j % len(fr)]
            out.append((s0 - 0.08,) + tuple(fr)); j += 1
        return out
    return f


def fin(c, tg, v=0.72):
    SH.fin(c, tg, v)


# ------------------------------------------------------------------ SCENES
def s_filing(c, t, tg):                     # o1-o4: dawn office, the 8-K
    _C[0] = c
    room(c, '#1d2740', '#0d1220', '#2a2633', fy=780)
    cam(c, 0.7)
    rr(c, 1260, 120, 520, 400, 10); fs(c, rgb('#2c3a55'), 6); vgrad(c, 1276, 136, 488, 368, rgb('#f2a65a'), rgb('#3a4a7a'))
    city_windows(c, 1276, 300, 488, 200, seed=3)
    cam(c, 1.0)
    c.rectangle(150, 640, 1500, 60); fs(c, rgb('#4a3428'), 6)
    monitor(c, 280, 300, 560, 340)
    glow(c, 560, 470, 420, rgb('#9fd3ff'), 0.25)
    k = ease((tg - T['o1'][0] - 0.6) / 0.8)
    if k > 0:
        document(c, 560, 470 + 40 * (1 - k), 500, 300, 'FORM 8-K', ['Huang resigns', 'Kress: interim CEO', 'Jones: first chair'],
                 highlight=0 if tg < at('o2', 'finance chief') else (1 if tg < at('o2', 'board chair') else 2),
                 hk=clamp((tg - at('o2', 'no founder')) / 0.6))
    calendar(c, 1060, 420, 'NOV', '12', 0.9)
    wall_clock(c, 1060, 230, 60, 6.4)
    steam(c, tg, 1360, 600)
    rr(c, 1320, 600, 80, 50, 8); fs(c, rgb('#e9e2d6'), 4)
    if tg > at('o3', 'eight hundred'):
        label_tag(c, 960, 860, '-$855B', back((tg - at('o3', 'eight hundred')) / 0.45), col='#ff8a7a', size=96, rot=-0.06)
    if tg > T['o4'][0]:
        k4 = ap(T['o4'][0])
        typed = 'DAY 11: HE IS BACK'
        rr(c, 560 - 300, 880, 600, 100, 16); fs(c, rgb('#f4d35e'), 5, k4); mark(c, typed, 560, 950, 64, INK, k4)
    _label('SANTA CLARA, CALIFORNIA - NOV 12, 2026', T['o1'][0] + 0.2)
    dust(c, tg, 200, 100, 1400, 600, n=24)
    fin(c, tg)


def s_desk(c, t, tg):                       # traders night shift (reused for skits)
    _C[0] = c
    room(c, '#1a2232', '#0c111b', '#24242c', fy=760)
    cam(c, 0.8)
    for k in range(4):
        monitor(c, 140 + k * 430, 170, 380, 240)
        vals = [math.sin(j * 0.35 + k) * 3 + (k - 1.5) - j * (0.25 if k != 2 else -0.05) for j in range(30)]
        chart_line(c, 160 + k * 430, 200, 340, 180, vals, 1.0, RED if k != 2 else rgb('#5ad17a'), 4)
    c.rectangle(-500, 470, W + 1000, 26); fill(c, rgb('#0a0a0e'))
    tick = 'NVDA -11.8%   AMD -3.1%   ARM +2.4%   SPX -1.2%   NASDAQ -1.9%   ' * 3
    x0 = -((tg * 160) % 1400)
    text(c, tick, x0, 490, 26, rgb('#ff8a7a'), font='Patrick Hand', bold=False, align='l')
    cam(c, 1.0)
    c.rectangle(180, 690, 1560, 70); fs(c, rgb('#3a3442'), 6)
    rr(c, 470, 600, 90, 60, 8); fs(c, rgb('#e9e2d6'), 4); steam(c, tg, 515, 600, 0.7)
    tired = 'worried' if tg < T['o8'][1] else 'neutral'
    who(c, TRADER_A, 640, 1010, 1.15, 'TRADER_A', 0.7, mood=('shocked' if during('o5') else tired))
    who(c, TRADER_B, 1280, 1010, 1.15, 'TRADER_B', 1.4, flip=True, mood=('happy' if during('e10') else 'neutral'))
    glow(c, 960, 300, 700, rgb('#9fd3ff'), 0.10)
    fin(c, tg)


def s_card_typed(lines):
    def draw(c, t, tg):
        rows = []
        for j, (lid, s, col) in enumerate(lines):
            rows.append((s, T[lid][0], T[lid][1] - 0.2, 470 + j * 130, 90 if len(s) < 26 else 70, col))
        typed_card(c, tg, rows)
    return draw


def s_boardroom(c, t, tg):                  # a1-a6
    _C[0] = c
    room(c, '#2b2a36', '#15141c', '#2a2026', fy=740)
    cam(c, 0.75)
    for k in range(3): rr(c, 260 + k * 520, 130, 300, 360, 8); fs(c, rgb('#3a3346'), 5)
    cam(c, 1.0)
    poly(c, [(260, 760), (1660, 760), (1760, 880), (160, 880)]); fs(c, rgb('#5a3d2b'), 6)
    gk = 1.0 if tg < T['a2'][0] else 0.4
    chair(c, 960, 760, 1.25, '#2a1f1a', 1.0, gk * (0.6 + 0.4 * math.sin(tg * 2)))
    if tg > at('a1', 'resigned'):
        stamp(c, 960, 380, 'RESIGNED', (tg - at('a1', 'resigned')) / 0.25, size=110, rot=-0.08)
    ka = ap(at('a2', 'colette'))
    if ka > 0:
        who(c, KRESS, 520 - 200 * (1 - ka), 1010, 1.1, seed=0.9, mood='neutral')
        _label('COLETTE KRESS - CFO + INTERIM CEO', at('a2', 'colette'))
        rr(c, 410, 600, 220, 60, 10); fs(c, rgb('#f4d35e'), 4); mark(c, 'CFO + CEO', 520, 645, 40)
    kj = ap(at('a2', 'harvey'))
    if kj > 0:
        who(c, JONES, 1420 + 200 * (1 - kj), 1010, 1.1, seed=1.6, flip=True)
        _label('HARVEY JONES - FIRST-EVER BOARD CHAIR', at('a2', 'harvey'))
    if tg > at('a3', 'first ever'):
        label_tag(c, 1420, 470, '1st CHAIR IN 33 YRS', back((tg - at('a3', 'first ever')) / 0.45), size=50, rot=0.05)
    if tg > T['a4'][0] - 0.2:
        k4 = ap(T['a4'][0])
        document(c, 960, 380, 760, 420, 'NEWS REPORTS', ['US intelligence concern', 'Megaspeed executive', 'China denies', 'second reported affair'],
                 highlight=(0 if tg < at('a4', 'megaspeed') else (1 if tg < T['a5'][0] else (2 if tg < at('a5', 'second') else 3))),
                 hk=clamp((tg - T['a4'][0]) / 0.8), rot=-0.02 * k4)
    dust(c, tg, 500, 100, 900, 500, n=20)
    fin(c, tg)


def s_cubicle(c, t, tg):                    # intern skits a7-a10, f6-f9
    _C[0] = c
    room(c, '#2d3b45', '#151d24', '#3a3a40', fy=760)
    cam(c, 0.8)
    rr(c, 640, 150, 640, 380, 10); fs(c, rgb('#e9e6df'), 5)
    second = tg > T['f6'][0] - 1
    mark(c, 'ORG CHART', 960, 210, 52)
    top = 'FOUNDER' if (not second and tg < T['a8'][0]) or (second and tg > at('f7', 'founder')) else 'CFO'
    if second and tg < at('f7', 'founder'): top = 'CFO'
    rr(c, 880, 240, 160, 60, 10); fs(c, rgb('#f4d35e'), 4); mark(c, top, 960, 285, 40)
    for k in range(5):
        line(c, 960, 300, 720 + k * 120, 380, 3)
        rr(c, 670 + k * 120, 380, 100, 50, 8); fs(c, rgb('#cfe3f0'), 3)
    if not second and tg > T['a10'][0]:
        line(c, 960, 300, 960, 240, 0.1)
        rr(c, 1060, 240, 160, 60, 10); fs(c, rgb('#f4d35e'), 4); mark(c, 'CFO', 1140, 285, 40)
        line(c, 1040, 270, 1060, 270, 4)
    if second and tg > T['f9'][0]:
        c.save(); c.translate(1180, 470); c.rotate(-0.6); rr(c, -6, -70, 12, 120, 3); fs(c, rgb('#f2b632'), 3); c.restore()
    cam(c, 1.0)
    c.rectangle(220, 690, 1480, 70); fs(c, rgb('#4a4650'), 6)
    who(c, INTERN, 700, 1010, 1.15, 'INTERN', 0.4, mood='worried' if during('a9') or during('f8') else 'neutral')
    who(c, ANALYST, 1240, 1010, 1.15, 'ANALYST', 1.1, flip=True, mood='neutral')
    fin(c, tg)


def s_diner(c, t, tg):                      # b1
    _C[0] = c
    room(c, '#3a2a2a', '#1a1214', '#5a2f2f', fy=760)
    cam(c, 0.75)
    rr(c, 300, 140, 1320, 330, 14); fs(c, rgb('#24324a'), 6); vgrad(c, 316, 156, 1288, 298, rgb('#0f1a2e'), rgb('#2a3a5e'))
    for k in range(6): c.arc(420 + k * 220, 300, 5, 0, 2 * math.pi); fill(c, rgb('#ffe9a8'))
    text(c, 'DINER', 1400, 250, 70, rgb('#ff6b8a'), a=flicker(tg, 2))
    cam(c, 1.0)
    rr(c, 360, 640, 1200, 60, 10); fs(c, rgb('#c8312c'), 6)
    for x in (500, 960, 1420): steam(c, tg, x, 640, 0.6); rr(c, x - 30, 600, 60, 44, 8); fs(c, rgb('#e9e2d6'), 4)
    who(c, JENSEN, 960, 1010, 1.05, seed=0.2, armR=0.9, jacket=None, shirt='#2f5e8a', hair='#1b1b1b')
    who(c, dict(skin='#f0d0b0', shirt='#6a8a4a', hair='#5a3a2a', style='short', beard='full'), 560, 1010, 1.0, seed=1.2)
    who(c, dict(skin='#f2d2b6', shirt='#8a5a7a', hair='#c8a060', style='curly', glasses=True), 1360, 1010, 1.0, seed=2.1, flip=True)
    k = ap(at('b1', 'sketch'))
    if k > 0:
        c.save(); c.translate(960, 560); c.rotate(-0.04); rr(c, -160, -60, 320, 110, 6); fs(c, rgb('#f3ead2'), 4, k)
        mark(c, 'chips! graphics!', 0, 10, 44, INK, k); c.restore()
    _label('SAN JOSE, CALIFORNIA - APRIL 1993', T['b1'][0] + 0.2)
    _label('JENSEN HUANG, AGE 30, CO-FOUNDER', at('b1', 'huang, aged'), 2.6)
    fin(c, tg)


def s_triangles(c, t, tg):                  # b2-b5
    _C[0] = c
    room(c, '#2b3340', '#141a22', '#2e2a30', fy=800)
    cam(c, 1.0)
    whiteboard(c, 220, 150, 1480, 560)
    k1 = ap(at('b2', 'curved'))
    c.save(); c.translate(560, 430)
    for j in range(7):
        c.move_to(-220, -150 + j * 50); c.curve_to(-80, -230 + j * 50, 80, -70 + j * 50, 220, -150 + j * 50)
        c.set_source_rgba(*rgb('#4f7cac'), k1); c.set_line_width(4); c.stroke()
    c.restore()
    mark(c, 'NVIDIA: CURVES', 560, 680, 54, rgb('#4f7cac'), k1)
    k2 = ap(at('b2', 'triangles'))
    for j in range(6):
        for i in range(6):
            x0, y0 = 1160 + i * 70, 250 + j * 70
            poly(c, [(x0, y0), (x0 + 70, y0), (x0, y0 + 70)]); c.set_source_rgba(*rgb('#c8312c'), k2); c.set_line_width(3); c.stroke()
    mark(c, 'THE STANDARD: TRIANGLES', 1360, 680, 54, rgb('#c8312c'), k2)
    if tg > at('b2', 'right answer'):
        stamp(c, 560, 430, 'WRONG BET', (tg - at('b2', 'right answer')) / 0.25, size=96, rot=-0.12)
    if tg > T['b3'][0] - 0.2:
        board_clear_w(c)
        ks = ap(at('b3', 'sega'))
        rr(c, 300, 240, 520, 300, 20); fs(c, rgb('#2f5e8a'), 6, ks); mark(c, 'GAMES CONSOLE', 560, 340, 50, (1, 1, 1), ks)
        mark(c, 'CHIP CONTRACT', 560, 410, 46, rgb('#f4d35e'), ks)
        kn = ap(at('b3', "won't work"))
        if kn > 0: stamp(c, 560, 440, "WON'T WORK", (tg - at('b3', "won't work")) / 0.25, size=70, rot=-0.1)
        kc = ap(at('b4', 'five million'))
        if kc > 0:
            coin(c, 1300, 420, 140 * back((tg - at('b4', 'five million')) / 0.4), '$5M', 1.0, '#e3b341')
            mark(c, 'Sega invests anyway', 1300, 640, 50, INK, kc)
        if tg > T['b5'][0] - 0.2:
            board_clear_w(c)
            calendar(c, 960, 420, 'RUNWAY', '30 DAYS', 1.5)
            mark(c, 'the house motto', 960, 650, 56, INK, ap(T['b5'][0]))
    fin(c, tg)


def board_clear_w(c): c.rectangle(220, 150, 1480, 560); fill(c, rgb('#f6f5f1'))


def s_garage(c, t, tg):                     # b6-b9 skit, 1990s office
    _C[0] = c
    room(c, '#3a3428', '#1d1a14', '#4a3a2a', fy=760)
    cam(c, 0.8)
    rr(c, 760, 160, 400, 300, 10); fs(c, rgb('#e9e2d6'), 5)
    mark(c, 'CASH LEFT', 960, 230, 50)
    c.rectangle(800, 270, 320 * (0.25 + 0.05 * math.sin(tg)), 60); fill(c, RED)
    c.rectangle(800, 270, 320, 60); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    calendar(c, 1400, 320, '1995', '30', 0.8)
    cam(c, 1.0)
    c.rectangle(300, 690, 1320, 70); fs(c, rgb('#6a4a32'), 6)
    rr(c, 860, 590, 200, 100, 8); fs(c, rgb('#cfc6b4'), 5); c.rectangle(880, 605, 160, 70); fill(c, rgb('#2a5a3a'))
    who(c, ENGINEER, 640, 1010, 1.15, 'ENGINEER', 0.5, mood='worried' if during('b8') else 'neutral')
    who(c, ACCOUNTANT, 1280, 1010, 1.15, 'ACCOUNTANT', 1.3, flip=True, mood='neutral')
    fin(c, tg)


def s_cuda(c, t, tg):                       # b10-b15
    _C[0] = c
    room(c, '#1e2a3a', '#0e141e', '#262a32', fy=820)
    cam(c, 1.0)
    whiteboard(c, 160, 110, 1600, 640)
    if tg < T['b11'][0] - 0.2:
        bars = [0.05, 0.3, 1.0]
        for k, (lab, v) in enumerate(zip(('1995', '1996', '1997'), bars)):
            h = 420 * v * ap(T['b10'][0] + k * 0.4); c.rectangle(560 + k * 300, 680 - h, 180, h); fs(c, GREEN, 5)
            mark(c, lab, 650 + k * 300, 730, 46)
        mark(c, '~1 million chips in 4 months', 960, 190, 60, INK, ap(at('b10', 'million')))
    elif tg < T['b12'][0] - 0.2:
        mark(c, '2006: CUDA', 960, 260, 110, GREEN, ap(T['b11'][0] + 0.5))
        mark(c, 'graphics chip -> any maths', 960, 420, 70, INK, ap(at('b11', 'ordinary maths')))
    elif tg < T['b13'][0] - 0.2:
        kp = ap(T['b12'][0] + 0.3)
        who(c, dict(skin='#f0d0b0', shirt='#5a4a6a', hair='#e0e0e0', style='bald', glasses=True), 460, 700, 0.9, seed=0.8, armR=1.3)
        mark(c, 'CPU: one professor', 460, 200, 56, INK, kp)
        rr(c, 560, 260, 120, 90, 10); fs(c, (1, 1, 1), 3, kp); mark(c, 'x^2 + ...', 620, 315, 34, INK, kp)
        ks = ap(at('b12', 'stadium'))
        mark(c, 'GPU: a stadium of students', 1260, 200, 56, GREEN, ks)
        for j in range(8):
            for i in range(14):
                if ks * 112 > j * 14 + i:
                    x, y = 940 + i * 46, 280 + j * 52
                    c.arc(x, y, 14, 0, 2 * math.pi); fs(c, rgb(('#e6c29c', '#c98e62', '#8d5a3b', '#f1c7a3')[(i + j) % 4]), 2)
                    if math.sin(tg * 6 + i * 1.3 + j) > 0.6: mark(c, '+', x + 16, y - 8, 22, GREEN)
    else:
        if tg < T['b15'][0] - 0.2:
            for k in range(2):
                kk = ap(at('b13', 'two nvidia') + k * 0.3)
                rr(c, 520 + k * 520, 300, 360, 170, 14); fs(c, rgb('#2a2d34'), 6, kk)
                for j in range(2): c.arc(620 + k * 520 + j * 160, 385, 52, 0, 2 * math.pi); fs(c, rgb('#5a5f6a'), 4, kk)
            mark(c, '2012: two gaming cards win the contest', 960, 220, 60, INK, ap(at('b13', 'twenty twelve')), maxw=1500)
            mark(c, 'AI = trillions of small sums', 960, 620, 72, GREEN, ap(T['b14'][0]))
        else:
            mark(c, 'Bets a spreadsheet rejects', 960, 300, 80, INK, ap(T['b15'][0] + 0.3))
            mark(c, 'approved by one man, for 33 years', 960, 450, 70, rgb('#c8312c'), ap(at('b15', 'one man')))
    fin(c, tg)


def s_orgchart(c, t, tg):                   # c1-c3
    _C[0] = c
    room(c, '#26303c', '#11161d', '#2a2a30', fy=820)
    cam(c, 1.0)
    whiteboard(c, 160, 110, 1600, 640)
    kp = ap(T['c1'][0] + 0.3)
    mark(c, 'MOST GIANTS', 520, 190, 56, INK, kp)
    for lv in range(4):
        n = 2 ** lv
        for i in range(n):
            x = 520 + (i - (n - 1) / 2) * (360 / max(1, n - 1) if n > 1 else 0)
            rr(c, x - 22, 240 + lv * 110, 44, 44, 8); fs(c, rgb('#4f7cac'), 3, kp)
    mark(c, 'a clear number two', 520, 700, 44, INK, ap(at('c1', 'number two')))
    kh = ap(T['c2'][0] + 0.3)
    mark(c, 'NVIDIA', 1330, 190, 56, GREEN, kh)
    cx, cy = 1330, 450
    n = int(60 * clamp((tg - at('c2', 'sixty')) / 1.5))
    for i in range(n):
        a = i / 60 * 2 * math.pi; x, y = cx + math.cos(a) * 230, cy + math.sin(a) * 210
        line(c, cx, cy, x, y, 2, INK, 0.5); c.arc(x, y, 10, 0, 2 * math.pi); fs(c, rgb('#9ab8d0'), 2)
    rr(c, cx - 60, cy - 40, 120, 80, 12); fs(c, GREEN, 4, kh); mark(c, 'CEO', cx, cy + 16, 46, INK, kh)
    if n > 0: mark(c, '~60 direct reports', 1330, 715, 48, INK, ap(at('c2', 'sixty')))
    if tg > T['c3'][0]:
        label_tag(c, 960, 860, 'KEY PERSON RISK', back((tg - at('c3', 'key person')) / 0.45), size=70, rot=-0.04)
    fin(c, tg)


def s_groupchat(c, t, tg):                  # c4-c8
    _C[0] = c
    room(c, '#23283a', '#10121c', '#222230', fy=900)
    cam(c, 1.0)
    rr(c, 660, 80, 600, 920, 60); fs(c, rgb('#1a1c22'), 8); c.rectangle(690, 150, 540, 790); fill(c, rgb('#eef1f4'))
    c.rectangle(690, 150, 540, 90); fill(c, rgb('#2e7d5b'))
    mark(c, 'ONE BIG COMPANY', 960, 195, 44, (1, 1, 1)); board_txt(c, '50,000 members, 1 admin', 960, 228, 26, (1, 1, 1))
    msgs = [('c5', 'can anyone add people?', 0), ('c6', 'no', 1), ('c7', 'pin a message? remove spam?', 0), ('c8', 'we wait for the admin', 1)]
    y = 300
    for lid, s, side in msgs:
        a = ap(T[lid][0])
        if a <= 0: continue
        w = 60 + len(s) * 15
        x = 720 if side == 0 else 1200 - w
        rr(c, x, y, w, 64, 20); fs(c, rgb('#dcf5d0') if side else (1, 1, 1), 3, a); board_txt(c, s, x + w / 2, y + 42, 30, INK, a)
        y += 90
    ka = ap(at('c4', 'one admin'))
    if ka > 0:
        rr(c, 720, 860, 480, 60, 14); fs(c, rgb('#f4d35e'), 3, ka); board_txt(c, 'ADMIN: offline', 960, 900, 32, INK, ka)
    who(c, TRADER_A, 330, 1060, 1.0, 'TRADER_A', 0.7)
    who(c, TRADER_B, 1590, 1060, 1.0, 'TRADER_B', 1.4, flip=True)
    fin(c, tg)


def s_value(c, t, tg):                      # c9-c11: the maths of a share price
    _C[0] = c
    room(c, '#26303c', '#11161d', '#2a2a30', fy=820)
    cam(c, 1.0)
    whiteboard(c, 160, 110, 1600, 640)
    years = 10
    k = clamp((tg - T['c9'][0] - 0.5) / 2.0)
    for i in range(years):
        if k * years <= i: continue
        h = 220 * (1.0 + 0.08 * i); x = 260 + i * 110
        shrink = 0.85 if tg > at('c10', 'fifteen percent less') else 1.0
        c.rectangle(x, 600 - h * shrink, 70, h * shrink); fs(c, GREEN if shrink == 1.0 else rgb('#a8c97a'), 3)
    mark(c, 'future profits, year by year', 760, 680, 44, INK, ap(T['c9'][0] + 0.5))
    ks = ap(at('c9', 'squeezed'))
    line(c, 1380, 300, 1460, 300, 6, INK, ks); poly(c, [(1460, 285), (1460, 315), (1485, 300)]); fill(c, INK, ks)
    v = 1.0 if tg < at('c10', 'fifteen percent less') else lerp(1.0, 0.85, ease((tg - at('c10', 'its value falls')) / 0.8))
    rr(c, 1500, 560 - 300 * v, 160, 300 * v, 10); fs(c, rgb('#4f7cac'), 4, ks)
    mark(c, 'value today', 1580, 680, 44, INK, ks)
    mark(c, '-15% future = -15% today', 960, 220, 64, rgb('#c8312c'), ap(at('c10', 'its value falls')))
    if tg > T['c11'][0]:
        label_tag(c, 960, 880, 'PERSON -> PERCENT', back((tg - at('c11', 'person into')) / 0.45), size=70, rot=-0.04)
    fin(c, tg)


def s_crash(c, t, tg):                      # d1-d4
    _C[0] = c
    room(c, '#2a1a1e', '#120a0c', '#241a1c', fy=860)
    cam(c, 1.0)
    rr(c, 180, 90, 1560, 720, 18); fs(c, rgb('#121418'), 8)
    days = ['FRI', 'MON', 'TUE', 'WED', 'THU']
    vals = [4.5, 4.36, 4.2, 4.05, 3.64]
    kk = clamp((tg - T['d1'][0] - 0.3) / 2.5)
    chart_line(c, 300, 200, 1000, 450, vals, kk, RED, 9, 3.4, 4.7)
    for i, d in enumerate(days): board_txt(c, d, 300 + i * 250, 720, 36, (0.8, 0.8, 0.8), ap(T['d1'][0] + i * 0.4))
    board_txt(c, 'NVIDIA market value ($ trillions)', 760, 160, 40, (0.9, 0.9, 0.9))
    if tg > at('d1', 'nineteen'):
        label_tag(c, 1480, 300, '-19%', back((tg - at('d1', 'nineteen')) / 0.45), col='#ff8a7a', size=96, rot=0.05)
    if tg > at('d2', 'eight hundred'):
        label_tag(c, 1480, 470, '-$855B', back((tg - at('d2', 'eight hundred')) / 0.45), col='#ff8a7a', size=80, rot=-0.04)
    if tg > T['d3'][0] - 0.2:
        a = ap(T['d3'][0])
        rr(c, 380, 560, 1160, 200, 20); c.set_source_rgba(0.08, 0.08, 0.1, 0.9 * a); c.fill()
        board_txt(c, '$855,000,000,000 / 42,000 staff', 960, 640, 54, (1, 1, 1), a)
        board_txt(c, '= about $%.0f million each' % PER_STAFF_M, 960, 720, 64, rgb('#ffd27a'), ap(at('d3', 'twenty million')))
    if tg > T['d4'][0] - 0.2:
        a = ap(T['d4'][0])
        rr(c, 380, 140, 1160, 400, 20); c.set_source_rgba(0.08, 0.08, 0.1, 0.95 * a); c.fill()
        board_txt(c, 'Odds of a permanent CEO by New Year', 960, 220, 46, (1, 1, 1), a)
        for i, (lab, v) in enumerate((('Nov 12', 45), ('Nov 13', 18.5))):
            h = 240 * v / 50 * ap(at('d4', 'forty-five') + i * 0.6)
            c.rectangle(720 + i * 300, 500 - h, 160, h); fs(c, rgb('#9ab8d0') if i == 0 else RED, 4)
            board_txt(c, '%g%%' % v, 800 + i * 300, 490 - h, 44, (1, 1, 1), ap(at('d4', 'forty-five') + i * 0.6))
            board_txt(c, lab, 800 + i * 300, 535, 34, (0.8, 0.8, 0.8), a)
    fin(c, tg)


def s_fund(c, t, tg):                       # d5-d6
    _C[0] = c
    room(c, '#2e3a30', '#141c16', '#2a2c26', fy=860)
    cam(c, 1.0)
    whiteboard(c, 160, 110, 1600, 640)
    cx, cy, r = 600, 430, 230
    k = ap(T['d5'][0] + 0.3)
    c.move_to(cx, cy); c.arc(cx, cy, r * k, -math.pi / 2 + 2 * math.pi * W_SPY, 1.5 * math.pi); c.close_path(); fs(c, rgb('#9ab8d0'), 4)
    pull = 30 * ap(at('d5', 'eight and a half'))
    a0, a1 = -math.pi / 2, -math.pi / 2 + 2 * math.pi * W_SPY
    mx, my = math.cos((a0 + a1) / 2) * pull, math.sin((a0 + a1) / 2) * pull
    c.move_to(cx + mx, cy + my); c.arc(cx + mx, cy + my, r * k, a0, a1); c.close_path(); fs(c, GREEN, 4)
    mark(c, 'biggest S&P 500 fund', 600, 720, 46, INK, k)
    mark(c, '8.5% Nvidia', 900, 220, 56, rgb('#4a7a00'), ap(at('d5', 'eight and a half')))
    rows = [('$10,000 in the fund', T['d6'][0]), ('x 8.5%% = $%d in Nvidia' % round(SLICE), at('d6', 'eight hundred')),
            ('x 19%% drop = -$%d' % round(HIT), at('d6', 'hundred and sixty'))]
    for j, (s, t0) in enumerate(rows):
        mark(c, s, 1280, 330 + j * 110, 60, INK if j < 2 else rgb('#c8312c'), ap(t0), maxw=780)
    fin(c, tg)


def s_living(c, t, tg):                     # d7-d10 saver skit
    _C[0] = c
    room(c, '#4a3a2e', '#22190f', '#5a4632', fy=760)
    cam(c, 0.8)
    rr(c, 1300, 160, 360, 260, 10); fs(c, rgb('#5a4a3a'), 6); vgrad(c, 1316, 176, 328, 228, rgb('#8fc4ef'), rgb('#f4d9a8'))
    rr(c, 300, 200, 220, 160, 8); fs(c, rgb('#c9b38a'), 5); mark(c, 'HOME', 410, 300, 44)
    cam(c, 1.0)
    rr(c, 300, 600, 600, 200, 40); fs(c, rgb('#7a3a3a'), 6)
    glow(c, 960, 400, 700, rgb('#ffcf87'), 0.18)
    who(c, SAVER, 640, 1010, 1.15, 'SAVER', 0.6, mood='worried' if during('d7') or during('d9') else 'neutral',
        armL=0.9, prop=None)
    rr(c, 500, 760, 70, 110, 10); fs(c, rgb('#1a1c22'), 4); c.rectangle(508, 770, 54, 80); fill(c, RED if math.sin(tg * 4) > 0 else rgb('#7a2020'))
    who(c, ANALYST, 1260, 1010, 1.15, 'ANALYST', 1.2, flip=True)
    if tg > at('d8', 'twelfth'):
        label_tag(c, 1260, 420, '1/12 = 8.3%', back((tg - at('d8', 'twelfth')) / 0.45), size=60, rot=0.05)
    fin(c, tg)


def s_policy(c, t, tg):                     # d11
    _C[0] = c
    room(c, '#1d2433', '#0c1019', '#1e222c', fy=860)
    cam(c, 1.0)
    k1 = ap(T['d11'][0] + 0.3)
    chair(c, 640, 760, 1.2, '#2a1f1a', k1, 0.5 * k1)
    mark(c, 'an empty chair', 640, 860, 56, (1, 1, 1), k1)
    k2 = ap(at('d11', 'national security'))
    c.save(); c.translate(1280, 520)
    poly(c, [(-200, 150), (0, -170), (200, 150)]); fs(c, rgb('#e9e2d6'), 6, k2)
    for i in range(4): c.rectangle(-150 + i * 80, -10, 36, 160); fill(c, rgb('#c9c3b6'), k2)
    c.restore()
    mark(c, 'export rules + security', 1280, 860, 56, (1, 1, 1), k2)
    if tg > at('d11', 'tangled'):
        mark(c, '+', 960, 560, 140, rgb('#f4d35e'), ap(at('d11', 'tangled')))
    fin(c, tg)


def s_earnings(c, t, tg):                   # e1-e6
    _C[0] = c
    room(c, '#1b2a26', '#0b1412', '#1c2422', fy=800)
    cam(c, 0.8)
    rr(c, 1080, 120, 700, 460, 16); fs(c, rgb('#0f1418'), 8)
    board_txt(c, 'Q3 FY27 RESULTS', 1430, 190, 46, GREEN)
    rows = [('Revenue', '$%.1fB' % REV, at('e2', 'one hundred')), ('Expected', '$%.1fB' % EST, at('e2', 'analysts')),
            ('Per day', '$%.2fB' % PER_DAY, at('e3', 'one point two seven')), ('Per hour', '$%.0fM' % PER_HOUR_M, at('e3', 'fifty-three')),
            ('Next quarter', '~$%dB' % NEXTQ, at('e5', 'hundred and thirty')), ('Next-year growth', '70% -> 75%', at('e5', 'seventy percent'))]
    for j, (a_, b_, t0) in enumerate(rows):
        a = ap(t0)
        board_txt(c, a_, 1140, 260 + j * 52, 34, (0.75, 0.8, 0.85), a, 'l'); board_txt(c, b_, 1720, 260 + j * 52, 38, (1, 1, 1), a, 'r')
    cam(c, 1.0)
    rr(c, 420, 700, 260, 300, 14); fs(c, rgb('#2b2f3a'), 6)
    line(c, 550, 700, 560, 620, 6); c.arc(560, 612, 12, 0, 2 * math.pi); fill(c, INK)
    who(c, KRESS, 550, 1030, 1.15, seed=0.9, armR=0.4)
    _label('COLETTE KRESS - INTERIM CEO, FIRST RESULTS', T['e1'][0] + 0.3)
    if tg > T['e4'][0] - 0.1:
        k = ap(T['e4'][0])
        cx, cy, r = 900, 420, 150
        c.move_to(cx, cy); c.arc(cx, cy, r * k, -math.pi / 2, -math.pi / 2 + 2 * math.pi * DC_SHARE); c.close_path(); fs(c, GREEN, 4)
        c.move_to(cx, cy); c.arc(cx, cy, r * k, -math.pi / 2 + 2 * math.pi * DC_SHARE, 1.5 * math.pi); c.close_path(); fs(c, rgb('#9ab8d0'), 4)
        text(c, '93c of $1: data centres', cx, cy + r + 60, 44, (1, 1, 1), a=k, maxw=520)
    if tg > at('e5', 'four percent'):
        label_tag(c, 1430, 660, '+4% AFTER HOURS', back((tg - at('e5', 'four percent')) / 0.45), size=56, rot=-0.04)
    if tg > T['e6'][0] - 0.1:
        a = ap(T['e6'][0])
        rr(c, 1080, 120, 700, 460, 16); c.set_source_rgba(0.04, 0.05, 0.06, 0.95 * a); c.fill()
        who(c, JONES, 1430, 560, 0.75, seed=1.6, flip=True)
        text(c, '"does not intend to', 1430, 210, 46, (1, 1, 1), font='Patrick Hand', bold=False, a=ap(at('e6', 'does not')))
        text(c, 'reinstate Jensen as CEO"', 1430, 262, 46, (1, 1, 1), font='Patrick Hand', bold=False, a=ap(at('e6', 'does not')))
        board_txt(c, '- Harvey Jones, chair, Nov 17', 1430, 310, 30, (0.75, 0.8, 0.85), ap(at('e6', 'does not')))
    fin(c, tg)


def s_orchard(c, t, tg):                    # e11
    _C[0] = c
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#f2b36b'), rgb('#7a4a6a'))
    glow(c, 1500, 300, 400, rgb('#ffe9a8'), 0.6)
    cam(c, 1.0)
    c.rectangle(-500, 760, W + 1000, 800); fill(c, rgb('#4a6a2e'))
    for k in range(5):
        x = 300 + k * 330
        c.rectangle(x - 18, 520, 36, 240); fs(c, rgb('#6b4a2e'), 5)
        c.arc(x, 470, 130, 0, 2 * math.pi); fs(c, rgb('#3d7a3a'), 6)
        for j in range(6):
            fx, fy = x + math.cos(j * 1.1 + k) * 80, 470 + math.sin(j * 1.7 + k) * 70
            c.arc(fx, fy, 16, 0, 2 * math.pi); fs(c, rgb('#e8492c'), 3)
    kb = ap(at('e11', 'orchard'))
    rr(c, 860, 840, 200, 110, 12); fs(c, rgb('#9a6b3f'), 5, kb)
    for j in range(5): c.arc(890 + j * 36, 840, 16, 0, 2 * math.pi); fs(c, rgb('#e8492c'), 3, kb)
    who(c, KRESS, 1180, 1030, 1.0, seed=0.9, armR=0.8)
    mark(c, 'planted years ago', 960, 160, 72, INK, ap(at('e11', 'somebody else')))
    mark(c, 'next trees: ?', 960, 250, 64, rgb('#7a1f2b'), ap(at('e11', 'planted next')))
    fin(c, tg, 0.6)


def s_uturn(c, t, tg):                      # f1-f5, f10-f12
    _C[0] = c
    room(c, '#2b2a36', '#15141c', '#2a2026', fy=740)
    cam(c, 1.0)
    poly(c, [(260, 760), (1660, 760), (1760, 880), (160, 880)]); fs(c, rgb('#5a3d2b'), 6)
    seg = 0 if tg < T['f3'][0] - 0.2 else (1 if tg < T['f4'][0] - 0.2 else (2 if tg < T['f10'][0] - 0.2 else 3))
    if seg == 0:
        n = int(1600 * clamp((tg - at('f1', 'sixteen hundred') + 1.2) / 1.5))
        rr(c, 560, 140, 800, 420, 16); fs(c, rgb('#eef1f4'), 6)
        mark(c, 'INTERNAL POST', 960, 210, 54)
        mark(c, '%s comments' % '{:,}'.format(n), 960, 330, 80, rgb('#2e7d5b'))
        for j in range(4): rr(c, 640, 380 + j * 42, 640, 30, 8); fs(c, rgb('#dcf5d0'), 2, ap(T['f1'][0] + j * 0.4))
        if tg > T['f2'][0] - 0.1:
            ka = ap(at('f2', 'investors'))
            for i in range(2): who(c, dict(skin='#f0d0b0', shirt='#2b2f3a', jacket='#2b2f3a', tie='#2f5e8a', hair='#5a4a3a', style='short'), 360 + i * 200, 1010, 0.95, seed=i, armR=1.4 * ka)
            kw = ap(at('f2', 'president'))
            c.save(); c.translate(1500, 820); c.scale(max(kw, 1e-3), max(kw, 1e-3))
            poly(c, [(-180, 0), (-180, -150), (0, -230), (180, -150), (180, 0)]); fs(c, (0.97, 0.97, 0.95), 6)
            for i in range(5): c.rectangle(-150 + i * 64, -140, 22, 140); fill(c, rgb('#d8d6cf'))
            c.restore()
            board_txt(c, 'public pressure', 1500, 880, 40, (1, 1, 1), kw)
    elif seg == 1:
        chair(c, 960, 760, 1.25, '#2a1f1a', 1.0, 0.6)
        kh = ap(at('f3', 'rene'))
        who(c, HAAS, 1380, 1010, 1.05, seed=0.4, flip=True)
        _label('RENE HAAS - CEO OF ARM (REPORTED APPROACH)', at('f3', 'rene'))
        mark(c, '7 years at Nvidia', 1380, 560, 50, (1, 1, 1), ap(at('f3', 'seven years')))
    elif seg == 2:
        calendar(c, 560, 360, 'NOV', '23', 1.2)
        board_txt(c, 'DAY 11', 560, 560, 60, rgb('#f4d35e'), ap(T['f4'][0]))
        for i in range(5):
            x = 900 + i * 150
            who(c, dict(skin=('#f0cfb0', '#c98e62', '#e8c6a2', '#8d5a3b', '#f2d2b6')[i], shirt='#f2f2f2', jacket='#2b2f3a', hair='#6a6a6a', style='short'),
                x, 1010, 0.8, seed=i * 0.7, armL=2.6 * ap(at('f4', 'unanimously') + i * 0.1))
        if tg > at('f4', 'again'):
            stamp(c, 1200, 330, 'REINSTATED', (tg - at('f4', 'again')) / 0.25, size=96, col='#2e9d4b', rot=-0.06)
        if tg > T['f5'][0] - 0.1:
            a = ap(T['f5'][0])
            rr(c, 700, 140, 1000, 120, 16); c.set_source_rgba(0.06, 0.06, 0.08, 0.9 * a); c.fill()
            board_txt(c, 'Nov 17: "does not intend..."   Nov 23: reinstated', 1200, 215, 40, (1, 1, 1), a, maxw=950)
    else:
        chair(c, 1170, 760, 1.05, '#2a1f1a', 1.0, 0.2)
        glow(c, 960, 800, 320, (1, 0.95, 0.85), 0.12)
        who(c, JENSEN, 960, 1010, 1.15, seed=0.2, mood='neutral')
        _label('JENSEN HUANG - REINSTATED NOV 23', T['f10'][0] + 0.2)
        vals = [3.64, 3.7, 3.9, 4.3, 4.55, 4.6]
        rr(c, 1260, 180, 520, 340, 14); fs(c, rgb('#121418'), 6)
        chart_line(c, 1300, 230, 440, 240, vals, ap(at('f10', 'close to a trillion'), 1.4), rgb('#5ad17a'), 7, 3.5, 4.7)
        if tg > at('f10', 'close to a trillion'):
            label_tag(c, 1520, 600, '+~$1T', back((tg - at('f10', 'close to a trillion')) / 0.45), size=80, rot=0.04)
        if tg > T['f11'][0] - 0.1:
            a = ap(T['f11'][0])
            rr(c, 140, 160, 900, 330, 16); c.set_source_rgba(0.06, 0.06, 0.08, 0.92 * a); c.fill()
            board_txt(c, 'He leaves:  -$855B', 590, 260, 60, rgb('#ff8a7a'), ap(at('f11', 'gone when')))
            board_txt(c, 'He returns:  +~$1,000B', 590, 360, 60, rgb('#7fe08a'), ap(at('f11', 'back when')))
            board_txt(c, '(other news moved it too)', 590, 440, 36, (0.8, 0.8, 0.8), ap(at('f11', 'other news')))
    fin(c, tg)


def s_hearing(c, t, tg):                    # g1-g3
    _C[0] = c
    room(c, '#3a3a46', '#1a1a22', '#3a2e26', fy=740)
    cam(c, 0.8)
    for i in range(7):
        c.rectangle(200 + i * 240, 120, 60, 440); fs(c, rgb('#d8d2c4'), 5)
    rr(c, 820, 130, 280, 120, 14); fs(c, rgb('#2e3a5c'), 5); mark(c, 'U.S. SENATE', 960, 205, 44, (1, 1, 1))
    cam(c, 1.0)
    rr(c, 160, 520, 1600, 140, 10); fs(c, rgb('#5a3d2b'), 6)
    for i in range(6):
        who(c, dict(skin=('#f0cfb0', '#c98e62', '#e8c6a2', '#8d5a3b', '#f2d2b6', '#d9a77f')[i], shirt='#f2f2f2', jacket='#2b2f3a', hair=('#6a6a6a', '#2a1d16', '#c8a060')[i % 3], style=('short', 'bald', 'bob')[i % 3]),
            300 + i * 260, 560, 0.55, seed=i * 0.6, mood='angry' if tg > T['g3'][0] + 1 else 'neutral')
    rr(c, 780, 820, 360, 80, 8); fs(c, rgb('#4a3428'), 5)
    glow(c, 960, 860, 320, (1, 0.95, 0.85), 0.14)
    who(c, JENSEN, 960, 1060, 1.0, seed=0.2, armR=0.4, mood='worried')
    _label('JENSEN HUANG - SENATE BANKING COMMITTEE, DEC 3', at('g2', 'two days later'))
    if tg > at('g2', 'twelve hours'):
        wall_clock(c, 1660, 760, 80, 12 * clamp((tg - at('g2', 'twelve hours')) / 2.0))
        board_txt(c, '~12 hours, Dec 1', 1660, 900, 34, (1, 1, 1), ap(at('g2', 'twelve hours')))
    topics = ['export controls', 'chips to China?', 'Megaspeed']
    for j, s in enumerate(topics):
        a = ap(at('g2', ('export', 'chips that', 'and megaspeed')[j]))
        rr(c, 120, 720 + j * 70, 360, 56, 10); fs(c, rgb('#f4d35e'), 3, a); board_txt(c, s, 300, 760 + j * 70, 34, INK, a)
    fin(c, tg)


def s_deadline(c, t, tg):                   # g4-g7, g12
    _C[0] = c
    room(c, '#2a1a1e', '#120a0c', '#241a1c', fy=860)
    cam(c, 1.0)
    if tg < T['g6'][0] - 0.2:
        calendar(c, 520, 420, 'DEC', '4', 1.4)
        document(c, 1180, 460, 620, 560, 'FORM 10-Q', ['quarter to Oct 25', 'due: Dec 4', 'expected: by Dec 9'], highlight=2,
                 hk=clamp((tg - at('g4', 'december ninth')) / 0.6))
        if tg > at('g4', 'miss the deadline'):
            stamp(c, 1180, 470, 'LATE', (tg - at('g4', 'miss the deadline')) / 0.25, size=130, rot=-0.15)
        if tg > T['g5'][0]:
            label_tag(c, 520, 760, '$138.81  (-7.8%)', back((tg - at('g5', 'eight percent')) / 0.45), col='#ff8a7a', size=60, rot=-0.04)
            board_txt(c, '42% below the October record', 520, 880, 44, (1, 1, 1), ap(at('g5', 'forty-two')))
    elif tg < T['g8'][0] - 0.2 or tg > T['g12'][0] - 0.2:
        rr(c, 180, 90, 1560, 720, 18); fs(c, rgb('#121418'), 8)
        if tg < T['g7'][0] - 0.2:
            for i, (lab, v, col) in enumerate((('Oct peak', PEAK_T, rgb('#9ab8d0')), ('Dec 4', DEC4_T, RED))):
                h = 520 * v / 6 * ap(T['g6'][0] + i * 0.6)
                c.rectangle(420 + i * 360, 740 - h, 220, h); fs(c, col, 5)
                board_txt(c, '$%.2fT' % v, 530 + i * 360, 720 - h, 50, (1, 1, 1), ap(T['g6'][0] + i * 0.6))
                board_txt(c, lab, 530 + i * 360, 790, 38, (0.8, 0.8, 0.8))
            board_txt(c, '-$%.1f trillion in ~7 weeks' % GONE_T, 1360, 330, 52, rgb('#ff8a7a'), ap(at('g6', 'two and a half')), maxw=700)
            board_txt(c, '= ~$%d per person on Earth' % round(PER_PERSON, -1), 1360, 430, 46, rgb('#ffd27a'), ap(at('g6', 'three hundred')), maxw=700)
        elif tg < T['g8'][0] - 0.2:
            board_txt(c, 'Aug 31 -> Dec 4', 960, 170, 46, (1, 1, 1))
            for i, (lab, v, col) in enumerate((('Big tech fund', XLK_FALL, rgb('#9ab8d0')), ('Nvidia', NVDA_FALL, RED))):
                h = 480 * v / 40 * ap(at('g7', ('fourteen', 'thirty-seven')[i]))
                c.rectangle(560 + i * 480, 230, 260, h); fs(c, col, 5)
                board_txt(c, '-%g%%' % v, 690 + i * 480, 280 + h, 54, (1, 1, 1), ap(at('g7', ('fourteen', 'thirty-seven')[i])))
                board_txt(c, lab, 690 + i * 480, 790, 38, (0.8, 0.8, 0.8))
            if tg > at('g7', 'twice'):
                label_tag(c, 1500, 500, '2.7x', back((tg - at('g7', 'twice')) / 0.45), size=80, rot=0.05)
        else:
            k = ap(T['g12'][0])
            chair(c, 880, 740, 0.95, '#2a1f1a', k, 0.4)
            glow(c, 700, 800, 300, (1, 0.95, 0.85), 0.12)
            who(c, JENSEN, 700, 1000, 0.9, seed=0.2, mood='neutral')
            mark(c, 'the asset', 700, 230, 64, rgb('#7fe08a'), ap(at('g12', 'one person is the plan')))
            mark(c, '= the risk', 1250, 400, 80, rgb('#ff8a7a'), ap(at('g12', 'problems become')))
    fin(c, tg)


def s_history(c, t, tg):                    # h1-h7
    _C[0] = c
    room(c, '#2d2a24', '#15130f', '#2a2520', fy=860)
    cam(c, 1.0)
    rr(c, 120, 100, 1680, 680, 14); fs(c, rgb('#3a2f26'), 6)
    line(c, 200, 600, 1720, 600, 6, rgb('#e9e2d6'))
    items = [('h2', 'HP', '2010', 'CEO out: expense', 360, '#2f5e8a'),
             ('h3', 'INTEL', '2018', 'CFO interim -> CEO', 760, '#3a7ac8'),
             ('h5', 'APPLE', '1985 / 1997', 'founder out, back', 1160, '#7a7a7a'),
             ('h6', 'APPLE', '2011', 'planned handover', 1560, '#2e9d4b')]
    for lid, co, yr, note, x, col in items:
        a = ap(T[lid][0])
        if a <= 0: continue
        rr(c, x - 150, 180, 300, 300, 18); fs(c, rgb('#efe6d4'), 5, a)
        rr(c, x - 110, 210, 220, 90, 14); fs(c, rgb(col), 4, a); mark(c, co, x, 272, 56, (1, 1, 1), a)
        mark(c, yr, x, 360, 60, INK, a); board_txt(c, note, x, 430, 32, INK, a, maxw=270)
        c.arc(x, 600, 16, 0, 2 * math.pi); fs(c, rgb('#f4d35e'), 4, a)
    if tg > at('h4', 'slipping'):
        board_txt(c, 'manufacturing delays', 760, 540, 32, rgb('#ff8a7a'), ap(at('h4', 'slipping')))
    if tg > at('h6', 'three hundred'):
        board_txt(c, '$350B -> ~$5T', 1560, 540, 40, rgb('#7fe08a'), ap(at('h6', 'three hundred')))
    if tg > T['h7'][0]:
        stamp(c, 960, 700, 'PLAN THE HANDOVER', (tg - at('h7', 'built in advance')) / 0.25, size=80, col='#2e9d4b', rot=-0.03)
    _label('HP 2010 - INTEL 2018 - APPLE 1985 & 2011', T['h1'][0] + 0.3)
    fin(c, tg)


def s_football(c, t, tg):                   # h8
    _C[0] = c
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#1a2a4a'), rgb('#0a1020'))
    for i in range(4): glow(c, 200 + i * 520, 80, 300, (1, 1, 0.9), 0.35)
    cam(c, 1.0)
    c.rectangle(-500, 520, W + 1000, 800); fill(c, rgb('#2f7a3a'))
    for i in range(8): c.rectangle(-300 + i * 340, 520, 170, 800); fill(c, rgb('#2a6e34'))
    line(c, -500, 700, W + 500, 700, 6, (1, 1, 1), 0.7)
    star_a = 1 - ap(at('h8', 'losing him for'), 0.6) * (1 if tg > at('h8', 'nobody on the bench') else 0)
    who(c, dict(skin='#c98e62', shirt='#c8312c', hair='#1b120d', style='short', pants='#f2f2f2'), 760, 1000, 1.05, seed=0.2, armL=2.4)
    rr(c, 700, 640, 120, 40, 8); fs(c, rgb('#f4d35e'), 3); board_txt(c, 'C', 760, 672, 30, INK)
    for j, s in enumerate(('CAPTAIN', 'COACH', 'PENALTIES')):
        a = ap(at('h8', ('captain', 'coach', 'penalty')[j]))
        rr(c, 900, 600 + j * 70, 240, 56, 10); fs(c, rgb('#f4d35e'), 3, a); board_txt(c, s, 1020, 640 + j * 70, 32, INK, a)
    rr(c, 1300, 860, 500, 80, 12); fs(c, rgb('#5a3d2b'), 5)
    board_txt(c, 'BENCH: empty', 1550, 912, 40, (1, 1, 1), ap(at('h8', 'nobody on the bench')))
    fin(c, tg)


def s_final(c, t, tg):                      # i1-i6
    _C[0] = c
    room(c, '#1d2740', '#0d1220', '#2a2633', fy=760)
    cam(c, 0.7)
    rr(c, 1260, 120, 520, 400, 10); fs(c, rgb('#2c3a55'), 6); vgrad(c, 1276, 136, 488, 368, rgb('#f2a65a'), rgb('#3a4a7a'))
    city_windows(c, 1276, 300, 488, 200, seed=5)
    cam(c, 1.0)
    poly(c, [(260, 760), (1660, 760), (1760, 880), (160, 880)]); fs(c, rgb('#5a3d2b'), 6)
    filled = tg > T['i5'][0]
    chair(c, 960 + (210 if filled else 0), 760, 1.25 if not filled else 1.05, '#2a1f1a', 1.0, 0.6 if not filled else 0.2)
    if filled:
        glow(c, 960, 800, 320, (1, 0.95, 0.85), 0.12)
        who(c, JENSEN, 960, 1010, 1.15, seed=0.2)
        for j, s in enumerate(('investigations: open', 'first board chair', 'successor: none named')):
            a = ap(at('i5', ('investigations', 'first chair', 'successor')[j]))
            rr(c, 1330, 560 + j * 90, 440, 66, 12); fs(c, rgb('#f4d35e'), 3, a); board_txt(c, s, 1550, 604 + j * 90, 34, INK, a)
    if T['i2'][0] - 0.1 < tg < T['i3'][0]:
        for j, s in enumerate(('record quarter', 'bigger forecast', '42,000 people working')):
            a = ap(at('i2', ('record', 'bigger', 'forty-two')[j]))
            rr(c, 160, 160 + j * 100, 460, 70, 12); fs(c, rgb('#7fe08a'), 3, a); board_txt(c, s, 390, 207 + j * 100, 36, INK, a)
    if T['i3'][0] - 0.1 < tg < T['i5'][0]:
        a = ap(T['i3'][0])
        rr(c, 160, 160, 760, 300, 16); c.set_source_rgba(0.06, 0.06, 0.08, 0.9 * a); c.fill()
        board_txt(c, 'not this quarter\'s chips...', 540, 250, 44, (1, 1, 1), a)
        board_txt(c, 'the NEXT big bet', 540, 340, 64, rgb('#ffd27a'), ap(at('i3', 'next big decision')))
        board_txt(c, 'who signs it?', 540, 420, 48, rgb('#ff8a7a'), ap(at('i3', 'who signs')))
    if at('i4', 'nobody knows') < tg < T['i5'][0]:
        label_tag(c, 960, 300, '? = HUNDREDS OF $BILLIONS', back((tg - at('i4', 'nobody knows')) / 0.45), size=50, rot=-0.04)
    dust(c, tg, 300, 100, 1300, 600, n=24)
    fin(c, tg)


# ------------------------------------------------------------------ the edit
WIDE, CLOSE_L, CLOSE_R, MID = (960, 540, 1.0), (680, 620, 1.45), (1260, 620, 1.45), (960, 560, 1.12)
SKIT = {'TRADER_A': CLOSE_L, 'TRADER_B': CLOSE_R, 'INTERN': (720, 620, 1.45), 'ANALYST': (1220, 620, 1.45),
        'SAVER': (680, 620, 1.45), 'ENGINEER': CLOSE_L, 'ACCOUNTANT': CLOSE_R, 'NAR': WIDE, '*': MID}
SPEC = [  # (first line, draw, name, ambience, frames)
    ('o1', s_filing, 'filing', 'office', [WIDE, (560, 470, 1.6), (960, 820, 1.4), (560, 900, 1.3)]),
    ('o5', s_desk, 'desk1', 'office', SKIT),
    ('o9', s_card_typed([('o9', 'Not the gossip. The money.', (1, 1, 1)), ('o10', 'What is one person worth?', rgb('#f4d35e'))]), 'card0', None, [WIDE]),
    ('ch1', None, 'card', None, None),
    ('a1', s_boardroom, 'board', 'hall', [WIDE, (960, 480, 1.35), (520, 700, 1.3), (1420, 700, 1.3), (960, 420, 1.25), (960, 420, 1.35), MID]),
    ('a7', s_cubicle, 'cube1', 'office', SKIT),
    ('ch2', None, 'card', None, None),
    ('b1', s_diner, 'diner', 'shop', [WIDE, (960, 640, 1.35)]),
    ('b2', s_triangles, 'tri', 'office', [WIDE, (560, 430, 1.35), (960, 430, 1.15), (1300, 430, 1.3), (960, 430, 1.2)]),
    ('b6', s_garage, 'garage', 'room', SKIT),
    ('b10', s_cuda, 'cuda', 'office', [WIDE, (960, 380, 1.2), (1260, 420, 1.3), (960, 380, 1.15), (960, 430, 1.1), (960, 380, 1.2)]),
    ('ch3', None, 'card', None, None),
    ('c1', s_orgchart, 'org', 'office', [(560, 430, 1.25), (1330, 450, 1.3), WIDE]),
    ('c4', s_groupchat, 'chat', 'living', [(960, 540, 1.05), (960, 420, 1.3)]),
    ('c9', s_value, 'value', 'office', [WIDE, (1300, 430, 1.25), (960, 600, 1.1)]),
    ('ch4', None, 'card', None, None),
    ('d1', s_crash, 'crash', 'office', [WIDE, (1300, 400, 1.3), (960, 660, 1.2), (960, 380, 1.2)]),
    ('d5', s_fund, 'fund', 'office', [(760, 430, 1.1), (1200, 440, 1.2)]),
    ('d7', s_living, 'living', 'living', SKIT),
    ('d11', s_policy, 'policy', 'office', [WIDE]),
    ('ch5', None, 'card', None, None),
    ('e1', s_earnings, 'earn', 'hall', [(760, 560, 1.15), (1430, 400, 1.35), (1430, 400, 1.4), (900, 500, 1.35), (1300, 480, 1.2), (1430, 300, 1.4)]),
    ('e7', s_desk, 'desk2', 'office', SKIT),
    ('e11', s_orchard, 'orchard', 'forest', [WIDE]),
    ('ch6', None, 'card', None, None),
    ('f1', s_uturn, 'uturn', 'hall', [(960, 420, 1.2), WIDE, (1200, 560, 1.15), (900, 600, 1.1), (1200, 300, 1.3)]),
    ('f6', s_cubicle, 'cube2', 'office', SKIT),
    ('f10', s_uturn, 'uturn2', 'hall', [(1250, 500, 1.15), (590, 330, 1.3), (960, 640, 1.3)]),
    ('ch7', None, 'card', None, None),
    ('g1', s_hearing, 'hearing', 'hall', [WIDE, (960, 760, 1.3), (960, 520, 1.15)]),
    ('g4', s_deadline, 'deadline', 'office', [(1180, 460, 1.15), (520, 560, 1.25), WIDE, (960, 450, 1.1)]),
    ('g8', s_desk, 'desk3', 'office', SKIT),
    ('g12', s_deadline, 'deadline2', 'office', [WIDE]),
    ('ch8', None, 'card', None, None),
    ('h1', s_history, 'hist', 'office', [WIDE, (360, 330, 1.5), (760, 330, 1.5), (760, 400, 1.35), (1160, 330, 1.5), (1560, 330, 1.5), (960, 600, 1.2)]),
    ('h8', s_football, 'football', 'stadium', [WIDE]),
    ('ch9', None, 'card', None, None),
    ('i1', s_final, 'final', 'office', [WIDE, (390, 300, 1.3), (540, 320, 1.3), (960, 400, 1.15), (1300, 640, 1.2), (960, 700, 1.4)]),
]
PLAN = []
for lid, fn, name, amb, frames in SPEC:
    if fn is None: PLAN.append((lid, SH.card(lid), 'card', None, None))
    else: PLAN.append((lid, fn, name, amb, keys(frames) if frames else None))
SCENES = build_scenes(SH, PLAN)
E.SHAKES[:] = [(at('o3', 'eight hundred'), 10), (at('a1', 'resigned'), 22), (at('b2', 'right answer'), 18),
               (at('d1', 'nineteen'), 10), (at('f4', 'again'), 20), (at('g4', 'miss the deadline'), 22), (at('h7', 'built in advance'), 14)]


def plan_sfx():
    s = sfx
    s(T['o1'][0] + 0.6, 'rustle'); s(at('o2', 'no founder'), 'chalk', 0.5); s(at('o3', 'eight hundred'), 'buzz', 0.6)
    s(T['o4'][0], 'thud', 0.7)
    for k in range(len('Not the gossip. The money.')): s(T['o9'][0] + k * 0.07, 'tick', 0.35)
    s(T['o10'][0], 'tick', 0.4); s(T['o10'][1] - 0.2, 'thud', 0.6)
    s(at('a1', 'resigned'), 'thud'); s(at('a2', 'colette'), 'pop'); s(at('a2', 'harvey'), 'pop'); s(at('a3', 'first ever'), 'pop')
    s(T['a4'][0], 'rustle'); s(at('a4', 'megaspeed'), 'chalk', 0.5); s(at('a5', 'second'), 'chalk', 0.5)
    s(T['a10'][1] + 0.1, 'rimshot', 0.5)
    s(at('b1', 'sketch'), 'scratch', 0.5); s(at('b2', 'curved'), 'swish', 0.5); s(at('b2', 'triangles'), 'swish', 0.5)
    s(at('b2', 'right answer'), 'thud'); s(at('b3', "won't work"), 'thud', 0.7); s(at('b4', 'five million'), 'cash')
    s(T['b5'][0], 'pop'); s(T['b9'][1] + 0.1, 'rimshot', 0.5)
    for k in range(3): s(T['b10'][0] + k * 0.4, 'pop', 0.5)
    s(T['b11'][0] + 0.5, 'chime', 0.6); s(at('b12', 'stadium'), 'applause', 0.35); s(at('b13', 'two nvidia'), 'pop')
    s(T['b14'][0], 'sweep', 0.5); s(at('b15', 'one man'), 'thud', 0.6)
    s(at('c1', 'number two'), 'pop', 0.5)
    for k in range(10): s(at('c2', 'sixty') + k * 0.15, 'tick', 0.4)
    s(at('c3', 'key person'), 'pop')
    for lid in ('c5', 'c6', 'c7', 'c8'): s(T[lid][0], 'plink_hi', 0.6)
    s(at('c10', 'its value falls'), 'slide', 0.6); s(at('c11', 'person into'), 'pop')
    s(at('d1', 'nineteen'), 'buzz'); s(at('d2', 'eight hundred'), 'thud'); s(at('d3', 'twenty million'), 'cash', 0.6)
    s(at('d4', 'forty-five'), 'pop', 0.5); s(at('d4', 'under twenty'), 'slide', 0.6)
    s(at('d5', 'eight and a half'), 'pop'); s(at('d6', 'hundred and sixty'), 'buzz', 0.5)
    s(T['d10'][1] + 0.1, 'rimshot', 0.5); s(at('d11', 'tangled'), 'thud', 0.5)
    s(at('e2', 'one hundred'), 'chime'); s(at('e3', 'one point two seven'), 'cash', 0.6); s(at('e4', 'ninety-three'), 'pop')
    s(at('e5', 'four percent'), 'ding'); s(at('e6', 'does not'), 'chalk', 0.4); s(T['e10'][1] + 0.1, 'rimshot', 0.5)
    s(at('e11', 'orchard'), 'rustle', 0.6)
    s(at('f1', 'sixteen hundred'), 'typing'); s(at('f2', 'president'), 'whoosh', 0.6); s(at('f3', 'rene'), 'pop')
    s(at('f4', 'unanimously'), 'clap', 0.6); s(at('f4', 'again'), 'thud'); s(T['f5'][0], 'scratch', 0.5)
    s(T['f9'][1] + 0.1, 'rimshot', 0.5); s(at('f10', 'close to a trillion'), 'chime'); s(at('f11', 'gone when'), 'buzz', 0.5)
    s(at('f11', 'back when'), 'ding')
    s(at('g2', 'twelve hours'), 'tick'); s(at('g2', 'two days later'), 'whoosh', 0.5); s(at('g3', 'angry'), 'groan', 0.4)
    s(at('g4', 'miss the deadline'), 'thud'); s(at('g5', 'eight percent'), 'buzz'); s(at('g6', 'two and a half'), 'slide', 0.6)
    s(at('g7', 'twice'), 'pop'); s(T['g11'][1] + 0.1, 'rimshot', 0.5); s(at('g12', 'problems become'), 'thud', 0.5)
    for lid in ('h2', 'h3', 'h5', 'h6'): s(T[lid][0], 'pop')
    s(at('h7', 'built in advance'), 'thud'); s(T['h8'][0], 'whistle', 0.5); s(at('h8', 'nobody on the bench'), 'groan', 0.4)
    s(at('i3', 'next big decision'), 'ding', 0.6); s(at('i4', 'nobody knows'), 'pop'); s(T['i5'][0], 'whoosh', 0.5)
    s(T['i6'][1], 'thud', 0.6)


plan_sfx()


def stills_times():
    return [T['o1'][0] + 2, at('o3', 'eight hundred') + 0.6, T['o6'][0] + 0.4, T['o10'][0] + 1, T['a2'][1] - 0.4, at('a4', 'megaspeed') + 1,
            T['a9'][0] + 0.4, at('b1', 'huang, aged') + 0.5, at('b2', 'right answer') + 0.5, at('b4', 'five million') + 0.8, T['b8'][0] + 0.4,
            at('b12', 'stadium') + 2, at('b13', 'two nvidia') + 1, at('c2', 'sixty') + 2, T['c7'][0] + 0.4, at('c10', 'its value falls') + 1.2,
            at('d2', 'eight hundred') + 1, at('d3', 'twenty million') + 0.5, at('d4', 'under twenty') + 0.5, at('d6', 'hundred and sixty') + 0.6,
            T['d8'][1] - 0.2, at('d11', 'tangled') + 0.5, at('e3', 'fifty-three') + 0.6, at('e4', 'ninety-three') + 1, at('e6', 'does not') + 1.5,
            T['e10'][0] + 0.4, at('e11', 'planted next') + 0.5, at('f1', 'sixteen hundred') + 1, at('f2', 'president') + 1, at('f3', 'seven years') + 0.5,
            at('f4', 'again') + 0.6, T['f5'][1] - 0.2, T['f8'][0] + 0.4, at('f11', 'other news') + 0.8, at('g2', 'megaspeed') + 0.5,
            at('g5', 'forty-two') + 0.5, at('g6', 'three hundred') + 0.6, at('g7', 'twice') + 0.6, T['g10'][0] + 0.3, at('g12', 'problems become') + 0.6,
            at('h3', 'bob swan') + 0.5, at('h6', 'three hundred') + 0.8, at('h7', 'built in advance') + 0.5, at('h8', 'nobody on the bench') + 0.5,
            at('i2', 'forty-two') + 0.5, at('i3', 'who signs') + 0.6, at('i5', 'successor') + 0.6, T['i6'][1] - 0.3]


if __name__ == '__main__':
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='tense', seed=233, bpm=84),
            audition_args=('NAR', NAR_CANDIDATES))
