"""
MINDSCOPE - "NVIDIA TRIED LIFE WITHOUT JENSEN HUANG. IT LASTED 11 DAYS."   (about 15 min, 1920x1080)  -- LIVELY CUT (v2)
FINGERPRINT: seed 233067234 | entry: a one-page filing at dawn | lens: the money | structure: calendar spine with a 1993 flashback |
motif: the empty CEO chair (wheeled out, priced in a museum, rolled back in, cracked under the weight) |
comparison worlds: a circus tent with one pole, a hospital drip, a quiz show, a juicer, a lift, a cake, golden handcuffs,
a relay baton, a football bench | skit cast: night-shift traders, a confused intern, a worried saver.
Every spoken sentence is its own beat with its own action scene (lively.py). Punch cards every ~30 s.
Figures as of 8 December 2026 (sources in script.md). Real people never speak; skit lines are generic characters.

Usage:  python video.py all | audition | stills | render | mix | chapters
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine as E
from engine import *
from toolkit import Show, SND
from lively import *

VOICES = {'NAR': ('en-US-ChristopherNeural', '+4%', '+0Hz'),
          'TRADER_A': ('en-US-EricNeural', '+6%', '+0Hz'), 'TRADER_B': ('en-US-MichelleNeural', '+6%', '+0Hz'),
          'INTERN': ('en-US-SteffanNeural', '+8%', '+0Hz'), 'ANALYST': ('en-US-AriaNeural', '+4%', '+0Hz'),
          'SAVER': ('en-AU-WilliamNeural', '+4%', '+0Hz'), 'ENGINEER': ('en-US-RogerNeural', '+4%', '+0Hz'),
          'ACCOUNTANT': ('en-GB-SoniaNeural', '+4%', '+0Hz')}
NAR_CANDIDATES = [('en-US-ChristopherNeural', '+4%', '+0Hz'), ('en-US-GuyNeural', '+4%', '+0Hz'),
                  ('en-US-EricNeural', '+0%', '+0Hz'), ('en-GB-RyanNeural', '+4%', '+0Hz')]
YEL_ = rgb('#f4d35e')
WH = (1, 1, 1)

BEATS = []


def B(i, spk, text_, scene, tts=None, **kw):
    BEATS.append((i, spk, text_, tts, scene, kw))


def CARD(i, title): BEATS.append((i, 'CARD', title, None, None, {}))


def PUNCH(i, rows, spoken=None):
    B(i, 'NAR', ' '.join(r[0] for r in rows) if spoken is None else spoken, 'typed', rows=rows, gap=0.35, fx=[(0.0, 'thud', 0.5)])


# ====================================================================== COLD OPEN
B('o1', 'NAR', "Thursday, November 12, 2026.", 'calendar_scene', "Thursday, November twelfth, twenty twenty-six.", flips=3, fx=[(0.1, 'rustle', 0.7)])
B('o2', 'NAR', "Before the opening bell, a one-page filing lands at the SEC.", 'filing', "Before the opening bell, a one-page filing lands at the S E C.", stage=0, fx=[(0.3, 'whoosh', 0.6), (0.6, 'thud', 0.4)])
B('o3', 'NAR', "The man who ran Nvidia for thirty-three years is gone.", 'stack_scene', gone=True, fx=[(0.6, 'pop', 0.8)])
B('o4', 'NAR', "The finance chief is suddenly in charge.", 'kress_desks', fx=[(0.3, 'swish', 0.5)])
B('o5', 'NAR', "And the company gets its first board chair, that same morning.", 'boardroom', mode='chairsign', fx=[(0.5, 'thud', 0.5)])
B('o6', 'NAR', "Within a week, as much as eight hundred and fifty-five billion dollars of value had vanished.", 'cash_vanish', fx=[(0.4, 'whoosh', 0.7), (0.55, 'buzz', 0.6)], shake=(0.5, 14))
B('o7', 'NAR', "Then, eleven days later, he walked back in.", 'door_return', fx=[(0.2, 'slide', 0.6), (0.6, 'thud', 0.8)], shake=(0.6, 18))
B('o8', 'TRADER_A', "Did the boss of a four trillion dollar company just leave?", 'trading', mood={'A': 'shocked'})
B('o9', 'TRADER_B', "And the person who does the spreadsheets is running it?", 'trading', mood={'A': 'shocked'})
B('o10', 'TRADER_A', "So who makes the big bets now?", 'trading', mood={'A': 'worried'})
B('o11', 'TRADER_B', "Nobody. That's what the market is pricing.", 'trading', fx=[(1.0, 'rimshot', 0.4)])
B('o12', 'NAR', "This is the story of those eleven days, told through the money.", 'museum', price='$ ?', sub='LOT 1: ONE EMPTY CHAIR')
PUNCH('o13', [("What is one person worth?", YEL_)])

# ====================================================================== CH1
CARD('ch1', 'DAY 0: THE EMPTY CHAIR')
B('a1', 'NAR', "The filing was barely a page.", 'filing', stage=3, fx=[(0.4, 'thud', 0.7)])
B('a2', 'NAR', "Jensen Huang had resigned as president, chief executive, and board member, effective immediately.", 'boardroom', mode='stamp', fx=[(0.4, 'thud', 1.0)], shake=(0.42, 22))
B('a3', 'NAR', "Colette Kress, finance chief since 2013, became interim CEO.", 'boardroom', "Colette Kress, finance chief since twenty thirteen, became interim C E O.", mode='kress',
  label='COLETTE KRESS', fx=[(0.2, 'pop', 0.6)])
B('a4', 'NAR', "She kept her finance job too.", 'kress_desks', fx=[(0.2, 'swish', 0.5), (0.6, 'swish', 0.5)])
B('a5', 'NAR', "And Harvey Jones became the board's first ever chair.", 'boardroom', mode='chairsign', label='HARVEY JONES', fx=[(0.6, 'pop', 0.6)])
PUNCH('a6', [("First ever.", WH), ("After thirty-three years.", YEL_)])
B('a7', 'NAR', "The trigger was a run of news reports.", 'newspapers', heads=('NVIDIA CEO OUT', 'SPY CONCERNS', 'BOARD ACTS'), sub='SOURCES: NEWS REPORTS',
  fx=[(0.1, 'whoosh', 0.6), (0.35, 'whoosh', 0.6), (0.6, 'whoosh', 0.6)])
B('a8', 'NAR', "US intelligence reportedly believed that Alice Huang, an executive at a Singapore chip buyer called Megaspeed, was working for China's spy agency.",
  'map_pin', "U S intelligence reportedly believed that Alice Huang, an executive at a Singapore chip buyer called Megaspeed, was working for China's spy agency.",
  fx=[(0.4, 'pop', 0.7)])
B('a9', 'NAR', "He had a relationship with her. She is no relation.", 'namecards', fx=[(0.1, 'pop', 0.5), (0.3, 'pop', 0.5), (0.7, 'buzz', 0.4)])
B('a10', 'NAR', "China denied the spying claims.", 'doc_stamp', title='STATEMENT', lines_=('the spying claims',), mark='DENIED', fx=[(0.45, 'thud', 0.8)])
B('a11', 'NAR', "Huang later told Congress he hadn't known, and had never been warned.", 'capitol')
B('a12', 'NAR', "Then came reports of a second affair, with an executive who reported to him.", 'newspapers', heads=('SECOND REPORT',), sub='EXECUTIVE WHO REPORTED TO HIM',
  fx=[(0.2, 'whoosh', 0.6)])
B('a13', 'NAR', "The board acted within days.", 'boardroom', mode='gavel', fx=[(0.4, 'thud', 1.0)], shake=(0.4, 16))
B('a14', 'INTERN', "So who's my boss's boss's boss now?", 'cubicle', top='?')
B('a15', 'ANALYST', "The finance chief.", 'cubicle', top='CFO')
B('a16', 'INTERN', "And who's the finance chief's boss?", 'cubicle', top='CFO')
B('a17', 'ANALYST', "Also the finance chief.", 'cubicle', top='CFO', loop=True, fx=[(1.0, 'rimshot', 0.45)])

# ====================================================================== CH2
CARD('ch2', '1993: THIRTY DAYS FROM BROKE')
B('b1', 'NAR', "To see how one exit could move eight hundred billion dollars, go back to April 1993.", 'calendar_scene',
  "To see how one exit could move eight hundred billion dollars, go back to April nineteen ninety-three.", month='APR', day='5', year='1993', flips=6,
  fx=[(0.2, 'rustle', 0.6), (0.5, 'rustle', 0.6)])
B('b2', 'NAR', "Three engineers sketch a chip company in a roadside diner in San Jose.", 'diner', mode='sketch', fx=[(0.3, 'scratch', 0.5)])
B('b3', 'NAR', "Huang, aged thirty, becomes the boss.", 'diner', mode='boss', fx=[(0.3, 'pop', 0.7)])
B('b4', 'NAR', "Their first chip draws 3D pictures from curved surfaces.", 'lab', "Their first chip draws three D pictures from curved surfaces.", mode='curves', fx=[(0.3, 'sweep', 0.5)])
B('b5', 'NAR', "Then Microsoft makes triangles the standard for PC games.", 'lab', "Then Microsoft makes triangles the standard for P C games.", mode='triangles', fx=[(0.3, 'plink', 0.5)])
B('b6', 'NAR', "Nvidia has built the right answer to the wrong question.", 'quiz', fx=[(0.2, 'ding', 0.5), (0.5, 'buzz', 0.9)])
B('b7', 'NAR', "Worse, its biggest customer, Sega, is paying for a console chip built the same doomed way.", 'sega_office', mode='doomed', fx=[(0.45, 'thud', 0.6)])
B('b8', 'NAR', "Huang tells Sega the design won't work, and that it should find someone else.", 'sega_office', mode='wontwork', fx=[(0.5, 'pop', 0.6)])
B('b9', 'NAR', "Then he asks Sega to invest the money anyway.", 'sega_office', mode='ask', fx=[(0.6, 'boing', 0.5)])
B('b10', 'NAR', "Sega puts in five million dollars.", 'hospital', fx=[(0.3, 'cash', 0.6), (0.5, 'ding', 0.6)])
B('b11', 'NAR', "It keeps the lights on.", 'bulb', fx=[(0.35, 'flash', 0.6)])
B('b12', 'NAR', "For years, Huang reminds staff that the company is always thirty days from going out of business.", 'hourglass', fx=[(0.5, 'swish', 0.6)])
B('b13', 'ENGINEER', "How long have we got?", 'garage')
B('b14', 'ACCOUNTANT', "About a month.", 'garage')
B('b15', 'ENGINEER', "That's what you said last month.", 'garage')
B('b16', 'ACCOUNTANT', "It's what I say every month.", 'garage', fx=[(1.0, 'rimshot', 0.45)])
B('b17', 'NAR', "In 1997, a new chip sells about a million units in four months.", 'store_rush', "In nineteen ninety-seven, a new chip sells about a million units in four months.",
  fx=[(0.2, 'cash', 0.4), (0.5, 'cash', 0.4), (0.8, 'cash', 0.4)])
B('b18', 'NAR', "Nvidia survives, then rules gaming graphics.", 'arcade', fx=[(0.3, 'applause', 0.5)])
B('b19', 'NAR', "Then, in 2006, comes the bet that matters most.", 'seed_scene', "Then, in two thousand six, comes the bet that matters most.", mode='plant', fx=[(0.4, 'thud', 0.4)])
B('b20', 'NAR', "It's called CUDA: software that lets anyone use a graphics chip for ordinary maths.", 'seed_scene', mode='packet', fx=[(0.1, 'pop', 0.7)])
B('b21', 'NAR', "A normal processor is one brilliant professor, solving hard problems one at a time.", 'professor', fx=[(0.3, 'chalk', 0.6), (0.6, 'chalk', 0.6)])
B('b22', 'NAR', "A graphics chip is a stadium full of students, each doing one easy sum, all at once.", 'stadium', mode='sums', fx=[(0.4, 'applause', 0.5)])
B('b23', 'NAR', "For years, almost nobody pays for it.", 'seed_scene', mode='nothing', fx=[(0.2, 'whistle', 0.3)])
B('b24', 'NAR', "Then, in 2012, a University of Toronto team wins an image recognition contest by a mile.", 'race',
  "Then, in twenty twelve, a University of Toronto team wins an image recognition contest by a mile.", fx=[(0.75, 'whistle', 0.6)])
B('b25', 'NAR', "Their network was trained on two Nvidia gaming cards.", 'podium', fx=[(0.2, 'pop', 0.6), (0.4, 'pop', 0.6), (0.6, 'chime', 0.6)])
B('b26', 'NAR', "Modern A I is mostly sums like those, trillions of them.", 'stadium', mode='banner', fx=[(0.2, 'sweep', 0.6)])
B('b27', 'NAR', "The stadium was already built, and Nvidia owned it.", 'seed_scene', mode='tree', fx=[(0.3, 'sweep', 0.6), (0.6, 'chime', 0.5)])
B('b28', 'NAR', "The bets that made Nvidia are the kind a careful spreadsheet rejects.", 'reject', fx=[(0.3, 'thud', 0.5), (0.5, 'thud', 0.5), (0.7, 'thud', 0.5)])
PUNCH('b29', [("And one man", WH), ("kept approving them.", YEL_)])

# ====================================================================== CH3
CARD('ch3', 'THE TENT WITH ONE POLE')
B('c1', 'NAR', "Most giant companies are built like a pyramid.", 'pyramid', fx=[(0.3, 'pop', 0.4), (0.6, 'pop', 0.4)])
B('c2', 'NAR', "Layers of managers, a clear number two, a successor in training.", 'pyramid', fx=[(0.2, 'pop', 0.5), (0.5, 'pop', 0.5), (0.8, 'pop', 0.5)])
B('c3', 'NAR', "Huang built something else: a circus tent, held up by one pole.", 'tent', mode='one', fx=[(0.5, 'pop', 0.6)])
B('c4', 'NAR', "By his own count, around sixty people reported straight to him.", 'tent', mode='ropes', fx=[(0.2, 'tick', 0.5), (0.4, 'tick', 0.5), (0.6, 'tick', 0.5)])
B('c5', 'NAR', "No chief operating officer. No successor named in public.", 'nameboards', fx=[(0.1, 'thud', 0.4), (0.55, 'thud', 0.4)])
B('c6', 'NAR', "Investors call this key person risk.", 'tent', mode='risk', fx=[(0.3, 'thud', 0.8)], shake=(0.3, 14))
B('c7', 'NAR', "Pull out the pole, and watch what happens to the tent.", 'tent', mode='pull', fx=[(0.35, 'slide', 0.6), (0.6, 'groan', 0.5)])
B('c8', 'NAR', "Or picture a group chat with fifty thousand members, and exactly one admin.", 'chat')
B('c9', 'TRADER_A', "Can anyone else add people?", 'chat', fx=[(0.0, 'plink_hi', 0.5)])
B('c10', 'TRADER_B', "No.", 'chat', fx=[(0.0, 'plink', 0.5)])
B('c11', 'TRADER_A', "Pin a message? Remove the spam?", 'chat', fx=[(0.0, 'plink_hi', 0.5)])
B('c12', 'TRADER_B', "We wait for him to come back online.", 'chat', fx=[(0.0, 'plink', 0.5), (1.0, 'rimshot', 0.4)])
B('c13', 'NAR', "Now the maths. A share price is a guess about every future profit, squeezed into today's money.", 'juicer', fx=[(0.5, 'swish', 0.5)])
B('c14', 'NAR', "Say investors decide the company will earn fifteen percent less without its founder.", 'juicer', less=True, fx=[(0.3, 'pop', 0.5)])
B('c15', 'NAR', "Its value drops about fifteen percent today, even if it sells exactly as many chips this week.", 'juicer', less=True, glass_drop=True, fx=[(0.4, 'slide', 0.6)])
PUNCH('c16', [("The market had to turn", WH), ("a person into a percentage.", YEL_)])

# ====================================================================== CH4
CARD('ch4', 'DAYS 1 TO 5: A PRICE ON A PERSON')
B('d1', 'NAR', "It did it fast.", 'elevator', start=0, end=0, fx=[(0.1, 'ding', 0.6)])
B('d2', 'NAR', "Nvidia fell nearly twelve percent that Thursday morning.", 'elevator', start=0, end=-11.8, fx=[(0.2, 'slide', 0.7)], shake=(0.3, 10))
B('d3', 'NAR', "And as much as nineteen percent from the previous Friday.", 'elevator', start=-11.8, end=-19, label='-19%', fx=[(0.7, 'thud', 1.0)], shake=(0.75, 24))
B('d4', 'NAR', "Nineteen percent of about four and a half trillion dollars is more than eight hundred and fifty-five billion.", 'cash_vanish', sub='19% of ~$4.5 trillion',
  fx=[(0.4, 'whoosh', 0.7), (0.55, 'buzz', 0.6)])
B('d5', 'NAR', "Spread across forty-two thousand employees, that's about twenty million dollars each.", 'workers', fx=[(0.35, 'whoosh', 0.5), (0.6, 'cash', 0.6)])
B('d6', 'NAR', "Prediction markets moved too.", 'weather', a0=45, a1=45)
B('d7', 'NAR', "The odds of a permanent boss by New Year fell from forty-five percent to under twenty, in a single day.", 'weather', fx=[(0.5, 'slide', 0.5)])
B('d8', 'NAR', "You didn't need to own Nvidia shares to feel it.", 'living')
B('d9', 'NAR', "In October, Nvidia was about eight and a half percent of the biggest S&P 500 fund.", 'cake',
  "In October, Nvidia was about eight and a half percent of the biggest S and P five hundred fund.", mode='slice', fx=[(0.4, 'pop', 0.6)])
B('d10', 'NAR', "Put ten thousand dollars in that fund, and about eight hundred and fifty of it sits in one company.", 'cake', mode='price', fx=[(0.3, 'swish', 0.5), (0.6, 'ding', 0.5)])
B('d11', 'NAR', "A nineteen percent drop in that slice takes about a hundred and sixty dollars off your total.", 'cake', mode='bite', fx=[(0.5, 'boing', 0.6), (0.8, 'buzz', 0.4)])
B('d12', 'SAVER', "My retirement fund dropped because of one man's private life?", 'living')
B('d13', 'ANALYST', "Your retirement fund is about one twelfth Nvidia.", 'living')
B('d14', 'SAVER', "I thought I was diversified.", 'living')
B('d15', 'ANALYST', "You are. Just not evenly.", 'living', fx=[(1.0, 'rimshot', 0.45)])
B('d16', 'NAR', "To be fair, the market wasn't only pricing an empty chair.", 'museum', price='$855B?', sub='NOT JUST THE CHAIR')
B('d17', 'NAR', "It was pricing national security questions, and whether Washington would make chip sales abroad harder.", 'export_gate', fx=[(0.6, 'thud', 0.6)])
PUNCH('d18', [("A person and a policy,", WH), ("tangled together.", YEL_)])

# ====================================================================== CH5
CARD('ch5', 'DAY 5: THE NUMBERS WITHOUT HIM')
B('e1', 'NAR', "Tuesday, November seventeenth.", 'calendar_scene', month='NOV', day='17', year=None, flips=2, fx=[(0.1, 'rustle', 0.6)])
B('e2', 'NAR', "For the first time ever, Nvidia reports its results without Jensen Huang.", 'stage', who='empty')
B('e3', 'NAR', "Kress reads them as chief executive.", 'stage', who='kress', fx=[(0.1, 'pop', 0.5)])
B('e4', 'NAR', "Revenue for the quarter: one hundred and fifteen point eight billion dollars.", 'scoreboard', rows=(('REVENUE', 115.8),), fx=[(0.15, 'tick', 0.4), (0.6, 'ding', 0.8)])
B('e5', 'NAR', "Analysts had expected about a hundred and nine.", 'scoreboard', rows=(('REVENUE', 115.8), ('EXPECTED', 109.1)), sub='BEAT', fx=[(0.6, 'chime', 0.6)])
B('e6', 'NAR', "Sales had more than doubled in a year.", 'towers', fx=[(0.3, 'cash', 0.5), (0.6, 'cash', 0.5)])
B('e7', 'NAR', "That's about one point two seven billion dollars a day.", 'vending', fx=[(0.2, 'cash', 0.5), (0.5, 'cash', 0.5)])
B('e8', 'NAR', "Fifty-three million dollars an hour, even while everyone slept.", 'vending', night=True, label='$53M / HOUR')
B('e9', 'NAR', "Ninety-three cents of every dollar came from data centres, the warehouses of chips that run A I.", 'coin_bite', fx=[(0.3, 'boing', 0.5)])
B('e10', 'NAR', "She forecast about a hundred and thirty billion for the next quarter.", 'gauge', mode='forecast', fx=[(0.4, 'sweep', 0.6)])
B('e11', 'NAR', "And raised next year's growth forecast from seventy percent to seventy-five.", 'gauge', mode='thermo', fx=[(0.4, 'plink_hi', 0.6)])
B('e12', 'NAR', "The stock rose more than four percent after hours.", 'elevator', start=0, end=4.1, up=True, label='+4%', fx=[(0.2, 'ding', 0.6)])
B('e13', 'NAR', "On the call, the new chair said the company, quote, does not intend to reinstate Jensen as CEO.", 'speakerphone',
  "On the call, the new chair said the company, quote, does not intend to reinstate Jensen as C E O.")
B('e14', 'NAR', "Reporters noticed Kress never said Huang's name.", 'reporters', fx=[(0.6, 'pop', 0.6)])
B('e15', 'TRADER_A', "Record quarter.", 'trading', green=True)
B('e16', 'TRADER_B', "Stock up four percent.", 'trading', green=True)
B('e17', 'TRADER_A', "So the founder didn't matter?", 'trading', green=True)
B('e18', 'TRADER_B', "Ask me again in three years.", 'trading', green=True, fx=[(1.0, 'rimshot', 0.45)])
B('e19', 'NAR', "Those chips were designed years earlier, and ordered months ago.", 'orchard', mode='harvest')
B('e20', 'NAR', "A quarter like this is a harvest from an orchard someone else planted.", 'orchard', mode='harvest', fx=[(0.4, 'rustle', 0.6)])
PUNCH('e21', [("It says nothing about", WH), ("what gets planted next.", YEL_)])

# ====================================================================== CH6
CARD('ch6', 'DAY 11: THE U-TURN')
B('f1', 'NAR', "Outside the boardroom, the pressure was building the other way.", 'boardroom', mode='stare', fx=[(0.3, 'groan', 0.4)])
B('f2', 'NAR', "An internal post asking the board to listen to staff drew more than sixteen hundred comments.", 'sticky', fx=[(0.2, 'plink', 0.4), (0.5, 'plink', 0.4), (0.8, 'plink', 0.4)])
B('f3', 'NAR', "Many of them called for Huang's return.", 'sticky', msg='COME BACK')
B('f4', 'NAR', "Two big investors asked the board to keep a return on the table.", 'boardroom', mode='table_chair', fx=[(0.4, 'thud', 0.6)])
B('f5', 'NAR', "And President Trump publicly urged the board, again and again, to bring him back.", 'white_house', fx=[(0.2, 'horn', 0.5)])
B('f6', 'NAR', "The board looked outside too.", 'boardroom', mode='telescope')
B('f7', 'NAR', "The Financial Times reported it approached Rene Haas, the boss of chip designer Arm, who once spent seven years at Nvidia.", 'haas_call', fx=[(0.05, 'plink_hi', 0.6), (0.15, 'plink_hi', 0.6)])
B('f8', 'NAR', "Monday, November twenty-third.", 'calendar_scene', month='NOV', day='23', year=None, flips=3, label='DAY 11', fx=[(0.1, 'rustle', 0.6)])
B('f9', 'NAR', "Eleven days after he resigned, the board voted unanimously to make Huang chief executive again.", 'boardroom', mode='rollin', label='REINSTATED',
  fx=[(0.2, 'slide', 0.7), (0.6, 'clap', 0.6), (0.75, 'thud', 0.8)], shake=(0.75, 18))
B('f10', 'NAR', "Kress went back to being finance chief.", 'kress_desks', both=False, fx=[(0.3, 'thud', 0.6)])
PUNCH('f11', [("Six days after", WH), ('"does not intend to."', YEL_)], spoken="Six days after the chair said it did not intend to.")
B('f12', 'INTERN', "So my boss's boss's boss is...", 'cubicle', top='?')
B('f13', 'ANALYST', "The founder. Again.", 'cubicle', top='FOUNDER')
B('f14', 'INTERN', "Should I update the org chart?", 'cubicle', top='FOUNDER')
B('f15', 'ANALYST', "Use a pencil.", 'cubicle', top='FOUNDER', pencil=True, fx=[(1.0, 'rimshot', 0.45)])
B('f16', 'NAR', "Investors cheered. Nvidia gained close to a trillion dollars of value after the return.", 'elevator', start=0, end=27, up=True, label='+~$1T', fx=[(0.2, 'applause', 0.5)])
B('f17', 'NAR', "And Arm reportedly gave Haas a pay package worth hundreds of millions, to make sure he stayed put.", 'handcuffs', fx=[(0.3, 'chime', 0.6)])
B('f18', 'NAR', "So here's the price tag the market wrote.", 'museum', price='?', sub='THE PRICE TAG')
B('f19', 'NAR', "About eight hundred and fifty billion dollars gone when he left. Close to a trillion back when he returned.", 'seesaw', fx=[(0.1, 'pop', 0.6), (0.45, 'slide', 0.6), (0.55, 'pop', 0.6)])
B('f20', 'NAR', "Other news moved the stock too. But the size of those swings is the answer.", 'pendulum', fx=[(0.2, 'swish', 0.5), (0.7, 'swish', 0.5)])
B('f21', 'NAR', "For a few weeks, one person was priced like one of the most valuable things on Earth.", 'scale_gold', fx=[(0.5, 'chime', 0.5)])

# ====================================================================== CH7
CARD('ch7', 'DAY 22: THE BILL COMES BACK')
B('g1', 'NAR', "A founder who returns brings everything attached to him.", 'suitcases', fx=[(0.3, 'rustle', 0.5)])
B('g2', 'NAR', "Including the questions.", 'suitcases', open_=True, fx=[(0.1, 'pop', 0.7)])
B('g3', 'NAR', "On December first, Huang spent about twelve hours behind closed doors with House committees.", 'closed_door', fx=[(0.2, 'tick', 0.5), (0.5, 'tick', 0.5), (0.8, 'tick', 0.5)])
B('g4', 'NAR', "Two days later, he testified in public to the Senate Banking Committee.", 'hearing', mode='testify', fx=[(0.1, 'whoosh', 0.5)])
B('g5', 'NAR', "Lawmakers asked about export controls, chips that may have reached China, and Megaspeed.", 'hearing', mode='questions', fx=[(0.2, 'pop', 0.6), (0.45, 'pop', 0.6), (0.7, 'pop', 0.6)])
B('g6', 'NAR', "He said Nvidia had complied with all US export laws.", 'hearing', "He said Nvidia had complied with all U S export laws.", mode='complied')
B('g7', 'NAR', "Several lawmakers left angry, and promised more hearings.", 'hearing', mode='angry', fx=[(0.3, 'groan', 0.5)])
B('g8', 'NAR', "Friday, December fourth.", 'calendar_scene', month='DEC', day='4', year=None, flips=2, fx=[(0.1, 'rustle', 0.6)])
B('g9', 'NAR', "A report said Nvidia would miss the deadline for its quarterly filing with the SEC.", 'train',
  "A report said Nvidia would miss the deadline for its quarterly filing with the S E C.", fx=[(0.3, 'horn', 0.5), (0.7, 'groan', 0.4)])
B('g10', 'NAR', "That evening, the company confirmed it, and said it expects to file by December ninth.", 'envelope_note', fx=[(0.5, 'pop', 0.6)])
B('g11', 'NAR', "The shares fell almost eight percent that day, to a hundred and thirty-eight dollars and eighty-one cents.", 'elevator', start=0, end=-7.8, label='$138.81',
  fx=[(0.2, 'slide', 0.7), (0.7, 'thud', 0.8)], shake=(0.72, 18))
B('g12', 'NAR', "About forty-two percent below the October record.", 'mountain', fx=[(0.3, 'slide', 0.6), (0.6, 'thud', 0.6)])
B('g13', 'NAR', "From a peak near five point eight eight trillion dollars to about three point three five.", 'ice', fx=[(0.2, 'sweep', 0.4)])
B('g14', 'NAR', "Around two and a half trillion dollars gone in seven weeks.", 'ice', fx=[(0.6, 'thud', 0.6)])
B('g15', 'NAR', "That's roughly three hundred dollars for every person on the planet.", 'globe_people', fx=[(0.4, 'cash', 0.6)])
B('g16', 'NAR', "Fairness check. A chill over A I spending hit the whole sector.", 'snowstorm', fx=[(0.1, 'whoosh', 0.6)])
B('g17', 'NAR', "But from the end of August to December fourth, the big tech fund fell about fourteen percent. Nvidia fell thirty-seven.", 'skiers', fx=[(0.3, 'swish', 0.6), (0.7, 'swish', 0.6)])
PUNCH('g18', [("More than twice as far.", YEL_)])
B('g19', 'TRADER_B', "So he came back, and the stock still fell.", 'trading')
B('g20', 'TRADER_A', "He came back with his calendar.", 'trading')
B('g21', 'TRADER_B', "What's in it?", 'trading')
B('g22', 'TRADER_A', "Hearings.", 'trading', mood={'A': 'worried'}, fx=[(1.0, 'rimshot', 0.45)])
B('g23', 'NAR', "That's the other side of key person risk.", 'cracked_chair', mode='label')
B('g24', 'NAR', "When one person is the plan, that person's problems become the company's problems.", 'cracked_chair', mode='load',
  fx=[(0.2, 'thud', 0.4), (0.35, 'thud', 0.4), (0.5, 'thud', 0.4), (0.7, 'scratch', 0.6)])
PUNCH('g25', [("In the chair,", WH), ("or out of it.", YEL_)])

# ====================================================================== CH8
CARD('ch8', 'THE OTHER EMPTY CHAIRS')
B('h1', 'NAR', "Nvidia isn't the first giant to lose its leader to a scandal. It's the first one this big.", 'chairs_hall', fx=[(0.2, 'pop', 0.4), (0.4, 'pop', 0.4), (0.6, 'pop', 0.4), (0.8, 'pop', 0.4)])
B('h2', 'NAR', "August 2010.", 'calendar_scene', "August twenty ten.", month='AUG', day='6', year='2010', flips=2, fx=[(0.1, 'rustle', 0.6)])
B('h3', 'NAR', "HP's chief executive, Mark Hurd, resigns after an internal investigation, linked to a relationship with a contractor, finds inaccurate expense reports.",
  'company_room', "H P's chief executive, Mark Hurd, resigns after an internal investigation, linked to a relationship with a contractor, finds inaccurate expense reports.",
  sign='HP', month='AUG', year='2010', mode='receipts', fx=[(0.5, 'thud', 0.7)])
B('h4', 'NAR', "June 2018.", 'calendar_scene', "June twenty eighteen.", month='JUN', day='21', year='2018', flips=2, fx=[(0.1, 'rustle', 0.6)])
B('h5', 'NAR', "Intel's chief executive, Brian Krzanich, resigns over a past consensual relationship with an employee.", 'company_room', sign='INTEL', month='JUN', year='2018', mode='empty',
  fx=[(0.5, 'thud', 0.7)])
B('h6', 'NAR', "Intel's finance chief, Bob Swan, steps in, and later gets the job for good.", 'company_room', sign='INTEL', month='JAN', year='2019', mode='cfo')
B('h7', 'NAR', "Under him, Intel's next manufacturing step keeps slipping.", 'conveyor', fx=[(0.5, 'groan', 0.4)])
B('h8', 'NAR', "In 2021, the board hands the job to an engineer, Pat Gelsinger.", 'company_room', "In twenty twenty-one, the board hands the job to an engineer, Pat Gelsinger.",
  sign='INTEL', month='FEB', year='2021', mode='engineer')
B('h9', 'NAR', "And then there's Apple, which lost Steve Jobs twice.", 'apple_scene', mode='twice', fx=[(0.6, 'pop', 0.6)])
B('h10', 'NAR', "In 1985, he was pushed out.", 'apple_scene', "In nineteen eighty-five, he was pushed out.", mode='out', fx=[(0.8, 'thud', 0.6)])
B('h11', 'NAR', "Twelve years later, Apple was close to running out of cash, and brought him back.", 'apple_scene', mode='rot', fx=[(0.5, 'chime', 0.5)])
B('h12', 'NAR', "In 2011, Jobs picked his own successor: Tim Cook, who had run Apple's operations for years.", 'apple_scene',
  "In twenty eleven, Jobs picked his own successor: Tim Cook, who had run Apple's operations for years.", mode='baton', fx=[(0.45, 'swish', 0.6)])
B('h13', 'NAR', "Apple was worth about three hundred and fifty billion dollars then. This November, about five trillion.", 'apple_scene', mode='grow', fx=[(0.3, 'sweep', 0.6)])
PUNCH('h14', [("The handover", WH), ("has to be built in advance.", YEL_)])
B('h15', 'NAR', "Think of a football club where one player is the captain, the coach and the penalty taker.", 'football', mode='star', fx=[(0.1, 'whistle', 0.5)])
B('h16', 'NAR', "Losing him for a match is survivable. Losing him with nobody on the bench is how seasons end.", 'football', mode='bench', fx=[(0.6, 'groan', 0.5)])

# ====================================================================== CH9
CARD('ch9', 'SO, WHAT IS ONE PERSON WORTH?')
B('i1', 'NAR', "Back to that Thursday morning, and the empty chair.", 'boardroom', mode='spotlight')
B('i2', 'NAR', "Run day to day, Nvidia without Huang did fine.", 'factory')
B('i3', 'NAR', "A record quarter. A bigger forecast. Forty-two thousand people kept shipping chips.", 'factory', trucks=True, fx=[(0.1, 'pop', 0.5), (0.4, 'pop', 0.5), (0.7, 'pop', 0.5)])
B('i4', 'NAR', "But the market was never pricing this quarter's chips.", 'price_cross', fx=[(0.4, 'buzz', 0.5)])
B('i5', 'NAR', "It was pricing the next big decision.", 'price_cross', fx=[(0.2, 'pop', 0.7)])
B('i6', 'NAR', "Who signs off on the next CUDA: the bet that earns almost nothing for six years, then changes everything?", 'seed_scene', mode='approve')
B('i7', 'NAR', "For eleven days, the honest answer was: nobody knows.", 'boardroom', mode='shrug', fx=[(0.6, 'boing', 0.5)])
B('i8', 'NAR', "And not knowing cost hundreds of billions of dollars.", 'cash_vanish', label='THE COST OF "?"', fx=[(0.4, 'whoosh', 0.7)])
B('i9', 'NAR', "Today, the founder is back.", 'boardroom', mode='filled')
B('i10', 'NAR', "The board has its first chair. The investigations are still open.", 'boardroom', mode='two_chairs')
B('i11', 'NAR', "And there is still no successor anyone has named.", 'nameboards')
PUNCH('i12', [("The chair is full again.", WH), ("The question it raised is still empty.", YEL_)])

# ====================================================================== build the show
L = [(i, spk, t, tts, kw.get('gap', 0.3 if spk == 'CARD' else (0.12 if spk == 'NAR' else 0.08))) for i, spk, t, tts, sc, kw in BEATS]
SH = Show(HERE, L, VOICES, 'nvidia_11_days.mp4', card_len=1.4, part_label='MINDSCOPE')
T = SH.T
talk = lambda s: SH.talk(s, E.TNOW)

LEFT = ('TRADER_A', 'INTERN', 'SAVER', 'ENGINEER')
CHAT = [('can anyone add people?', 0, 'c9'), ('no', 1, 'c10'), ('pin a message? remove spam?', 0, 'c11'), ('we wait for the admin', 1, 'c12')]
SCN = {
    'trading': lambda c, k, tg, **kw: trading(c, k, tg, talk=talk, **kw),
    'cubicle': lambda c, k, tg, **kw: cubicle(c, k, tg, talk=talk, **kw),
    'garage': lambda c, k, tg, **kw: garage(c, k, tg, talk=talk),
    'living': lambda c, k, tg, **kw: living(c, k, tg, talk=talk),
    'chat': lambda c, k, tg, **kw: phone_chat(c, k, tg, msgs=[(s, sd, T[i][0]) for s, sd, i in CHAT], talk=talk),
}
DEFAULT_CAM = {'chat': (960, 540, 1.0), 'typed': (960, 540, 1.0)}
AMB = {'trading': 'office', 'cubicle': 'office', 'garage': 'room', 'living': 'living', 'diner': 'shop', 'stadium': 'stadium', 'football': 'stadium',
       'hearing': 'hall', 'boardroom': 'hall', 'orchard': 'forest', 'race': 'stadium', 'arcade': 'party', 'store_rush': 'shop', 'stage': 'hall',
       'museum': 'hall', 'export_gate': 'none', 'snowstorm': 'winter', 'white_house': 'crowd', 'reporters': 'crowd', 'typed': None}


def draw_beat(fn, kw, lid, label=None):
    args = {k: v for k, v in kw.items() if k not in ('gap', 'fx', 'shake', 'cam')}
    def draw(c, t, tg):
        a, b = T[lid]
        k = clamp((tg - a) / max(0.2, b - a))
        fn(c, k, tg, **args)
        screen(c)
        if fn is not SCN.get('chat') and not getattr(fn, '_typed', False): vignette(c, 0.45)
        SH.caption(c, tg)
    return draw


SCENES, prev_end = [], 0.0
for n, (i, spk, t, tts, sc, kw) in enumerate(BEATS):
    a = 0.0 if n == 0 else (T[i][0] - (0.0 if spk == 'CARD' else 0.12))
    b = (T[BEATS[n + 1][0]][0] - (0.0 if BEATS[n + 1][1] == 'CARD' else 0.12)) if n + 1 < len(BEATS) else SH.END
    if spk == 'CARD':
        SCENES.append(Scene('card', a, b, SH.card(i), [(a, b, (960, 540, 1.0), (960, 540, 1.04), smooth)]))
        SH.sfx(a, 'whoosh', 0.6)
        continue
    if sc == 'typed':
        fn = typed(kw['rows']); fn._typed = True
    else:
        fn = SCN.get(sc) or globals()[sc]
    if spk != 'NAR' and sc != 'chat':
        cx, cy, z = (680, 600, 1.35) if spk in LEFT else (1240, 600, 1.35)
        shots = [(a, b, (cx, cy, z), (cx + 6, cy - 4, z * 1.03), smooth)]
    else:
        cx, cy, z = kw.get('cam', DEFAULT_CAM.get(sc, (960, 540, 1.0)))
        mid = (a + b) / 2
        if b - a > 6.5 and sc not in ('typed', 'chat'):          # long line: cut to a closer framing halfway
            shots = [(a, mid, (cx, cy, z), (cx + 10, cy - 6, z * 1.04), smooth), (mid, b, (cx, cy - 40, z * 1.18), (cx + 12, cy - 46, z * 1.22), smooth)]
        else:
            shots = [(a, b, (cx, cy, z), (cx + 10, cy - 6, z * 1.06), smooth)]
    enter = 'fade' if n > 0 and BEATS[n - 1][1] == 'CARD' else 'cut'
    SCENES.append(Scene(sc, a, b, draw_beat(fn, kw, i), shots, enter=enter))
    amb = AMB.get(sc, 'office')
    if amb: SH.AMBI.append((a, b, amb, 1.0))
    s0, s1 = T[i]
    for frac, name, g in kw.get('fx', []): SH.sfx(s0 + frac * (s1 - s0), name, g)
    if 'shake' in kw: E.SHAKES.append((s0 + kw['shake'][0] * (s1 - s0), kw['shake'][1]))
    if sc == 'typed':
        nch = sum(len(r[0]) for r in kw['rows'])
        for q in range(0, nch, 2): SH.sfx(s0 + (q / nch) / 1.25 * (s1 - s0), 'tick', 0.3)


def stills_times():
    out = []
    for i, spk, t, tts, sc, kw in BEATS:
        if spk == 'CARD': continue
        a, b = T[i]; out.append(a + 0.7 * (b - a))
    return out


if __name__ == '__main__':
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='tense', seed=233, bpm=92),
            audition_args=('NAR', NAR_CANDIDATES))
