"""
MINDSCOPE - "WARREN BUFFETT'S WORST INVESTMENT MADE HIM A TRILLION DOLLARS"   (about 15 min, 1920x1080, lively cut)
FINGERPRINT: seed 771204319 | entry: the hero on a giant snowball | lens: the money (compounding) |
structure: hook montage -> life in order -> the maths -> the end -> what happens now | motif: the snowball (rolling, growing,
handed over at the bottom of the hill) | comparison worlds: an umbrella shop, a candy shop, a cola vending checkbook, a road of ages |
skit cast: Omaha neighbours, mill workers, an insurance clerk, night-shift traders, a saver.
Hook built on the measured Paper Billions grammar: hero shot (0-1.5 s) -> typed problem card by 2 s -> 2-3 s metaphor montage ->
reversal -> typed punch -> skit -> the question.
Figures as of 8 December 2026 (sources in script.md). Real people never speak invented lines; quotes are exact and attributed.

Usage:  python video.py all | audition | stills | render | mix | chapters        (QA: python qa_overlap.py)
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine as E
from engine import *
from toolkit import Show
from lively import *
from buffett_scenes import *

VOICES = {'NAR': ('en-US-ChristopherNeural', '+4%', '+0Hz'),
          'TRADER_A': ('en-US-EricNeural', '+6%', '+0Hz'), 'TRADER_B': ('en-US-MichelleNeural', '+6%', '+0Hz'),
          'NEIGHBOUR_A': ('en-US-RogerNeural', '+2%', '+0Hz'), 'NEIGHBOUR_B': ('en-US-AriaNeural', '+4%', '+0Hz'),
          'WORKER_A': ('en-US-SteffanNeural', '+6%', '+0Hz'), 'WORKER_B': ('en-GB-SoniaNeural', '+4%', '+0Hz'),
          'CUSTOMER': ('en-AU-WilliamNeural', '+4%', '+0Hz'), 'CLERK': ('en-US-AriaNeural', '+4%', '+0Hz'),
          'SAVER': ('en-AU-WilliamNeural', '+4%', '+0Hz'), 'ANALYST': ('en-US-MichelleNeural', '+4%', '+0Hz')}
NAR_CANDIDATES = [('en-US-ChristopherNeural', '+4%', '+0Hz'), ('en-US-GuyNeural', '+4%', '+0Hz'), ('en-GB-RyanNeural', '+4%', '+0Hz')]
YEL_ = rgb('#f4d35e'); WH = (1, 1, 1)

BEATS = []


def B(i, spk, text_, scene, tts=None, **kw): BEATS.append((i, spk, text_, tts, scene, kw))
def CARD(i, title): BEATS.append((i, 'CARD', title, None, None, {}))
def PUNCH(i, rows, spoken=None, tts=None):
    B(i, 'NAR', ' '.join(r[0] for r in rows) if spoken is None else spoken, 'typed', tts, rows=rows, gap=0.3, fx=[(0.0, 'thud', 0.5)])


# ====================================================================== HOOK (measured grammar)
B('h1', 'NAR', "This is Warren.", 'hero', gap=0.05, fx=[(0.0, 'whoosh', 0.6)])
PUNCH('h2', [("He built a $1.2 trillion company", WH), ("out of his worst mistake.", YEL_)],
      tts="He built a one point two trillion dollar company out of his worst mistake.")
B('h3', 'NAR', "At eleven, he bought his first stock.", 'broker', mode='buy', fx=[(0.4, 'cash', 0.6)])
B('h4', 'NAR', "At thirty-four, he got angry over twelve and a half cents.", 'letters', fx=[(0.5, 'whoosh', 0.5), (0.8, 'buzz', 0.5)])
B('h5', 'NAR', "So he bought the whole company. A dying textile mill.", 'mill', mode='buy', fx=[(0.3, 'rustle', 0.6)])
B('h6', 'NAR', "He later called it a two hundred billion dollar blunder.", 'mill', mode='blunder', fx=[(0.35, 'thud', 1.0)], shake=(0.38, 22))
B('h7', 'NAR', "Then he rolled it into the biggest snowball in money history.", 'snow_roll', fx=[(0.1, 'slide', 0.6), (0.7, 'chime', 0.6)])
B('h8', 'NAR', "Every thousand dollars invested with him in 1965 became about sixty-one million.", 'cheque',
  "Every thousand dollars invested with him in nineteen sixty-five became about sixty-one million.", amount='$61,000,000', title='FROM $1,000 IN 1965', payee='YOU',
  fx=[(0.25, 'pop', 0.7), (0.5, 'cash', 0.7)])
B('h9', 'NAR', "On December the first, at ninety-six, Warren Buffett died.", 'bench', fx=[(0.2, 'chime', 0.4)])
PUNCH('h10', [("The snowball is still rolling.", WH), ("Someone else has to steer it now.", YEL_)])
B('h11', 'NEIGHBOUR_A', "He lived in that house since nineteen fifty-eight.", 'porch')
B('h12', 'NEIGHBOUR_B', "Paid thirty-one thousand five hundred dollars for it.", 'porch')
B('h13', 'NEIGHBOUR_A', "He could have bought the whole street.", 'porch')
B('h14', 'NEIGHBOUR_B', "He bought railways instead.", 'porch', fx=[(1.0, 'rimshot', 0.45)])
B('h15', 'NAR', "So how does a twelve-cent grudge turn into a trillion dollars? And what happens to it now?", 'museum_snow', price='$1.2T', sub='LOT 1: ONE SNOWBALL',
  fx=[(0.6, 'pop', 0.5)])

# ====================================================================== CH1
CARD('ch1', '$114.75')
B('a1', 'NAR', "Omaha, Nebraska. 1942.", 'calendar_scene', "Omaha, Nebraska. Nineteen forty-two.", month='MAR', day='11', year='1942', flips=4, fx=[(0.2, 'rustle', 0.6)])
B('a2', 'NAR', "An eleven year old boy spends every penny he has saved, a hundred and fourteen dollars and seventy-five cents, on three shares of an oil company called Cities Service.",
  'broker', mode='buy', fx=[(0.6, 'cash', 0.6)])
B('a3', 'NAR', "Within weeks, the price falls from thirty-eight dollars to twenty-seven.", 'broker', mode='drop', fx=[(0.4, 'slide', 0.6)])
B('a4', 'NAR', "His older sister, who went in with him, isn't impressed.", 'broker', mode='drop', fx=[(0.6, 'groan', 0.4)])
B('a5', 'NAR', "When it climbs back to forty, he sells, for a five dollar profit.", 'broker', mode='sell', fx=[(0.5, 'ding', 0.6)])
B('a6', 'NAR', "Then the stock keeps going. All the way to two hundred and two dollars.", 'broker', mode='regret', fx=[(0.3, 'sweep', 0.6), (0.7, 'trombone', 0.5)], shake=(0.7, 12))
B('a7', 'TRADER_A', "I sold at forty.", 'trading', green=True)
B('a8', 'TRADER_B', "And now?", 'trading', green=True)
B('a9', 'TRADER_A', "Two hundred and two.", 'trading', green=True, mood={'A': 'shocked'})
B('a10', 'TRADER_B', "So you learned patience.", 'trading', green=True, fx=[(1.0, 'rimshot', 0.45)])
B('a11', 'NAR', "It was the lesson he'd repeat for the next eighty years: the money is made by waiting.", 'waiting', fx=[(0.5, 'swish', 0.5)])
B('a12', 'NAR', "As a teenager he delivered newspapers, about a hundred and seventy-five dollars a month.", 'paper_route', fx=[(0.3, 'pop', 0.4), (0.6, 'pop', 0.4)])
B('a13', 'NAR', "At fourteen, he put twelve hundred dollars into forty acres of farmland.", 'farm_pinball', mode='farm', fx=[(0.5, 'ding', 0.5)])
B('a14', 'NAR', "He put a pinball machine in a barbershop, then two more, and sold the little business for twelve hundred dollars.", 'farm_pinball', mode='pinball',
  fx=[(0.3, 'boing', 0.5), (0.5, 'boing', 0.5), (0.8, 'cash', 0.5)])
B('a15', 'NAR', "At twenty-five, he started a partnership, investing money for family and friends.", 'partnership', fx=[(0.4, 'pop', 0.5)])
B('a16', 'NAR', "And in 1962, he found a cheap stock he couldn't resist.", 'mill', "And in nineteen sixty-two, he found a cheap stock he couldn't resist.", mode='none')
PUNCH('a17', [("It was the worst", WH), ("investment of his life.", YEL_)])

# ====================================================================== CH2
CARD('ch2', 'TWELVE AND A HALF CENTS')
B('b1', 'NAR', "Berkshire Hathaway was a dying textile mill in New England. Its shares cost about eight dollars.", 'mill', mode='dying', fx=[(0.3, 'groan', 0.4)])
B('b2', 'NAR', "Every year it shut another factory, and every time, it bought back some of its own shares with the cash.", 'mill', mode='dying', fx=[(0.5, 'thud', 0.5)])
B('b3', 'NAR', "Buffett's plan was simple. Buy cheap, then sell the shares back to the company for a quick profit.", 'cash_vanish', label='BUY CHEAP, SELL BACK', sub=None,
  fx=[(0.4, 'cash', 0.5)])
B('b4', 'NAR', "In 1964, he met the boss, Seabury Stanton. They agreed a price: eleven dollars and fifty cents a share.", 'letters',
  "In nineteen sixty-four, he met the boss, Seabury Stanton. They agreed a price: eleven dollars and fifty cents a share.", fx=[(0.7, 'clap', 0.4)])
B('b5', 'NAR', "Then the official letter arrived. Eleven and three eighths. Twelve and a half cents less.", 'letters', fx=[(0.3, 'whoosh', 0.6), (0.7, 'buzz', 0.7)])
B('b6', 'NAR', "Buffett was furious. So instead of selling, he kept buying.", 'mill', mode='buy', fx=[(0.4, 'rustle', 0.6), (0.7, 'rustle', 0.6)])
B('b7', 'NAR', "By 1965 he controlled the company, and Stanton was out.", 'mill', "By nineteen sixty-five he controlled the company, and Stanton was out.", mode='fire',
  fx=[(0.5, 'slide', 0.6)])
B('b8', 'WORKER_A', "New owner.", 'mill_workers')
B('b9', 'WORKER_B', "What's he like?", 'mill_workers')
B('b10', 'WORKER_A', "Thirty-four, from Nebraska, and angry about twelve cents.", 'mill_workers')
B('b11', 'WORKER_B', "So, a relaxed guy.", 'mill_workers', fx=[(1.0, 'rimshot', 0.45)])
B('b12', 'NAR', "Now he owned a business he didn't even want. Cloth from New England couldn't compete with cheaper mills elsewhere.", 'mill', mode='dying', fx=[(0.5, 'groan', 0.4)])
B('b13', 'NAR', "He poured money into it for twenty years. The last mills closed in 1985.", 'mill', "He poured money into it for twenty years. The last mills closed in nineteen eighty-five.",
  mode='dying', fx=[(0.7, 'thud', 0.6)])
B('b14', 'NAR', "In 2010 he told CNBC the whole adventure cost him about two hundred billion dollars, compared with buying a good business instead.", 'mill',
  "In twenty ten he told C N B C the whole adventure cost him about two hundred billion dollars, compared with buying a good business instead.", mode='blunder',
  fx=[(0.35, 'thud', 1.0)], shake=(0.38, 20))
PUNCH('b15', [("But he kept the name.", WH), ("And the shell.", YEL_)])

# ====================================================================== CH3
CARD('ch3', "OTHER PEOPLE'S MONEY")
B('c1', 'NAR', "In 1967, Berkshire paid eight point six million dollars for a small Omaha insurer called National Indemnity.", 'float_growth',
  "In nineteen sixty-seven, Berkshire paid eight point six million dollars for a small Omaha insurer called National Indemnity.", grow=False, fx=[(0.4, 'pop', 0.6)])
B('c2', 'NAR', "It sounds boring. It was the engine of everything that came next.", 'snow_roll', y0=1967, y1=2026, v0=8.6e6, v1=1.22e12)
B('c3', 'NAR', "Here's how insurance works. Customers pay you today.", 'umbrella', mode='pay', fx=[(0.2, 'cash', 0.4), (0.5, 'cash', 0.4), (0.8, 'cash', 0.4)])
B('c4', 'NAR', "Claims arrive later. Sometimes years later.", 'umbrella', mode='rain', fx=[(0.2, 'whoosh', 0.4)])
B('c5', 'NAR', "In between, the money sits with you. That pile is called the float.", 'umbrella', mode='invest', fx=[(0.4, 'pop', 0.6)])
B('c6', 'NAR', "And you're allowed to invest it.", 'umbrella', mode='invest', fx=[(0.3, 'chime', 0.5)])
B('c7', 'CUSTOMER', "So I pay you now?", 'counter')
B('c8', 'CLERK', "Yes.", 'counter')
B('c9', 'CUSTOMER', "And you pay me if something goes wrong?", 'counter')
B('c10', 'CLERK', "Later. If it does.", 'counter')
B('c11', 'CUSTOMER', "And until then?", 'counter')
B('c12', 'CLERK', "Until then, a man in Omaha buys stocks with it.", 'counter', fx=[(1.0, 'rimshot', 0.45)])
B('c13', 'NAR', "National Indemnity came with about twenty million dollars of float.", 'float_growth', grow=False, fx=[(0.2, 'tick', 0.5)])
B('c14', 'NAR', "By September this year, Berkshire's float was about a hundred and seventy-eight billion dollars.", 'float_growth', fx=[(0.3, 'sweep', 0.6), (0.7, 'chime', 0.6)])
B('c15', 'NAR', "Free money to invest, as long as the insurance makes a profit too. And he insisted it did.", 'cheque', amount='$178.5 BILLION', title="OTHER PEOPLE'S MONEY TO INVEST",
  payee='BERKSHIRE', fx=[(0.3, 'cash', 0.6)])
PUNCH('c16', [("Most investors use their own money.", WH), ("He used everyone's.", YEL_)])

# ====================================================================== CH4
CARD('ch4', 'THE CANDY LESSON')
B('d1', 'NAR', "Early on, Buffett hunted for cheap, ugly companies. He called them cigar butts: one last free puff.", 'mill', mode='none')
B('d2', 'NAR', "His partner Charlie Munger pushed a different idea. Pay a fair price for a wonderful business.", 'munger', fx=[(0.6, 'pop', 0.5)])
B('d3', 'NAR', "In 1972, they paid twenty-five million dollars for See's Candies, a chocolate maker in California.", 'candy',
  "In nineteen seventy-two, they paid twenty-five million dollars for See's Candies, a chocolate maker in California.", fx=[(0.3, 'pop', 0.5)])
B('d4', 'NAR', "The magic: people loved it so much they kept buying it, even as the price went up every year.", 'candy', fx=[(0.3, 'cash', 0.4), (0.6, 'cash', 0.4)])
B('d5', 'NAR', "Buffett said it has made more than two billion dollars of pretax profit.", 'cheque', amount='$2 BILLION+', title="FROM A $25M CANDY SHOP", fx=[(0.3, 'chime', 0.6)])
B('d6', 'NAR', "And that cash was used to buy other businesses. The snowball picks up snow.", 'snow_roll', y0=1972, y1=1988, v0=25e6, v1=2e9, fx=[(0.3, 'slide', 0.5)])
B('d7', 'NAR', "In 1988, after a stock market crash, Berkshire spent about one point three billion dollars on Coca-Cola shares.", 'soda',
  "In nineteen eighty-eight, after a stock market crash, Berkshire spent about one point three billion dollars on Coca-Cola shares.", fx=[(0.4, 'pop', 0.5)])
B('d8', 'NAR', "It never sold a share. In 1994, the yearly dividend was seventy-five million. Last year, eight hundred and sixteen million.", 'soda',
  "It never sold a share. In nineteen ninety-four, the yearly dividend was seventy-five million. Last year, eight hundred and sixteen million.", fx=[(0.3, 'tick', 0.5), (0.7, 'cash', 0.6)])
B('d9', 'NAR', "That's about ninety-three thousand dollars an hour, for doing nothing.", 'vending', label='$93K / HOUR', night=True, fx=[(0.3, 'cash', 0.5)])
B('d10', 'NAR', "Later he did the same with railways, energy companies, and even Apple.", 'empire', fx=[(0.15, 'pop', 0.5), (0.4, 'pop', 0.5), (0.65, 'pop', 0.5)])
B('d11', 'NAR', "Every May, thousands of people flew to Omaha to hear him and Munger answer questions for hours.", 'omaha_meeting', fx=[(0.4, 'applause', 0.5)])
PUNCH('d12', [("Wonderful businesses.", WH), ("Held forever.", YEL_)])

# ====================================================================== CH5
CARD('ch5', 'THE SNOWBALL MATHS')
B('e1', 'NAR', "Here is the number that made him a legend.", 'snow_two', fx=[(0.3, 'sweep', 0.5)])
B('e2', 'NAR', "From 1965 to 2025, Berkshire's share price grew about nineteen point seven percent a year.", 'snow_two',
  "From nineteen sixty-five to twenty twenty-five, Berkshire's share price grew about nineteen point seven percent a year.")
B('e3', 'NAR', "The S&P 500, with dividends, grew about ten and a half.", 'snow_two', "The S and P five hundred, with dividends, grew about ten and a half.")
B('e4', 'NAR', "That gap looks small. Watch it compound.", 'snow_two', fx=[(0.5, 'slide', 0.6)])
B('e5', 'NAR', "A thousand dollars in the index became about four hundred and sixty thousand. In Berkshire, about sixty-one million.", 'snow_two', fx=[(0.4, 'ding', 0.5), (0.8, 'chime', 0.6)])
B('e6', 'NAR', "A hundred and thirty-two times more.", 'cheque', amount='132 x MORE', title='SAME $1,000, SAME 60 YEARS', fx=[(0.3, 'thud', 0.7)], shake=(0.3, 12))
B('e7', 'NAR', "Here's how to check it in your head. Divide seventy-two by the growth rate.", 'doubling')
B('e8', 'NAR', "Seventy-two divided by about twenty is roughly three point seven. So the money doubles every three point seven years.", 'doubling', fx=[(0.5, 'chalk', 0.5)])
B('e9', 'NAR', "Sixty years is about sixteen doublings. Two, four, eight, all the way to about sixty-five thousand times.", 'doubling',
  fx=[(0.2, 'plink', 0.4), (0.35, 'plink', 0.4), (0.5, 'plink_hi', 0.4), (0.8, 'chime', 0.6)])
B('e10', 'NAR', "And because the biggest doublings come last, more than ninety-nine percent of his fortune arrived after his fiftieth birthday.", 'age_road',
  fx=[(0.2, 'pop', 0.4), (0.4, 'pop', 0.4), (0.6, 'pop', 0.4), (0.85, 'chime', 0.6)])
B('e11', 'NAR', "He was a millionaire at thirty. A billionaire at fifty-six.", 'age_road')
PUNCH('e12', [("The secret ingredient", WH), ("was time.", YEL_)])
B('e13', 'NAR', "Fairness check. The giant gap was built mostly before 2003. Since then, Berkshire has roughly matched the index, sometimes trailing it.", 'fair_race',
  "Fairness check. The giant gap was built mostly before two thousand three. Since then, Berkshire has roughly matched the index, sometimes trailing it.")
B('e14', 'NAR', "And for most people, Buffett's own advice was a very low-cost S&P 500 index fund.", 'index_letter',
  "And for most people, Buffett's own advice was a very low-cost S and P five hundred index fund.", fx=[(0.5, 'pop', 0.5)])
B('e15', 'SAVER', "So I shouldn't try to be the next Buffett?", 'living')
B('e16', 'ANALYST', "Buffett told you to buy the boring fund.", 'living')
B('e17', 'SAVER', "That's it?", 'living')
B('e18', 'ANALYST', "That, and sixty years.", 'living', fx=[(1.0, 'rimshot', 0.45)])

# ====================================================================== CH6
CARD('ch6', 'GIVING IT ALL BACK')
B('f1', 'NAR', "For all that money, he lived in the same Omaha house he bought in 1958, for thirty-one thousand five hundred dollars.", 'house',
  "For all that money, he lived in the same Omaha house he bought in nineteen fifty-eight, for thirty-one thousand five hundred dollars.", fx=[(0.6, 'ding', 0.5)])
B('f2', 'NAR', "In 2006, he promised to give almost all of his fortune away.", 'giving', "In two thousand six, he promised to give almost all of his fortune away.")
B('f3', 'NAR', "By last year, five foundations had received Berkshire shares worth more than sixty billion dollars.", 'giving', fx=[(0.3, 'cash', 0.4), (0.6, 'cash', 0.4)])
B('f4', 'NAR', "In 2010, with Bill and Melinda Gates, he launched the Giving Pledge, asking other billionaires to give away at least half.", 'cheque',
  "In twenty ten, with Bill and Melinda Gates, he launched the Giving Pledge, asking other billionaires to give away at least half.", amount='AT LEAST HALF', title='THE GIVING PLEDGE, 2010',
  payee='THE WORLD')
B('f5', 'NAR', "His will sends about ninety-nine point five percent of what's left to charity, through his children's foundations, by the end of 2034.", 'doc_stamp',
  "His will sends about ninety-nine point five percent of what's left to charity, through his children's foundations, by the end of twenty thirty-four.", title='HIS WILL',
  lines_=('99.5% to charity', 'by Dec 31, 2034'), mark='99.5%', col='#2e9d4b', fx=[(0.45, 'thud', 0.6)])
PUNCH('f6', [("He made it slowly.", WH), ("He gave it away on purpose.", YEL_)])

# ====================================================================== CH7
CARD('ch7', 'DECEMBER 1')
B('g1', 'NAR', "He stepped down as chief executive at the end of 2025, at ninety-five. Greg Abel took over.", 'snow_bottom',
  "He stepped down as chief executive at the end of twenty twenty-five, at ninety-five. Greg Abel took over.", who='abel')
B('g2', 'NAR', "In September, his son Howard became chairman.", 'calendar_scene', month='SEP', day='26', year='2026', flips=2, label='HOWARD BUFFETT: CHAIR')
B('g3', 'NAR', "On Tuesday, December the first, Berkshire announced that he had died peacefully, at ninety-six.", 'bench', fx=[(0.3, 'chime', 0.4)])
B('g4', 'NAR', "His son wrote that Berkshire and the world had lost a man who meant so much to so many.", 'quote_card',
  lines_=('"Berkshire and the world lost a man', 'who meant so much to so many."'), who='HOWARD BUFFETT, DEC 1, 2026')
B('g5', 'NAR', "In 2017, a shareholder asked what would happen to the stock when he died. He said this.", 'omaha_meeting',
  "In twenty seventeen, a shareholder asked what would happen to the stock when he died. He said this.")
B('g6', 'NAR', "If I died tonight, the stock would go up tomorrow.", 'quote_card', gap=0.4)
B('g7', 'NAR', "The B shares slipped about one percent after hours. The next day they wobbled, then closed slightly higher.", 'ticker_calm', fx=[(0.4, 'slide', 0.4), (0.8, 'ding', 0.5)])
PUNCH('g8', [("Even his exit", WH), ("was planned.", YEL_)])

# ====================================================================== CH8
CARD('ch8', 'GREG ON HIS OWN')
B('i1', 'NAR', "Now the snowball belongs to Greg Abel. And it's a strange one.", 'snow_bottom', who='abel')
B('i2', 'NAR', "At the end of September, Berkshire held three hundred and fifty-two billion dollars in cash and Treasury bills.", 'cash_mountain', fx=[(0.3, 'cash', 0.6)])
B('i3', 'NAR', "That's more cash than almost any company on Earth, sitting and waiting.", 'cash_mountain', label='WAITING...')
B('i4', 'NAR', "Abel has started using some of it, buying back nine point six billion dollars of Berkshire stock in a single quarter.", 'cheque', amount='$9.6 BILLION',
  title='SHARE BUYBACKS, Q3 2026', payee='BERKSHIRE OWNERS')
B('i5', 'NAR', "But some investors want more: spend it, or start paying a dividend.", 'knocking', fx=[(0.2, 'thud', 0.4), (0.4, 'thud', 0.4), (0.6, 'thud', 0.4)])
B('i6', 'NAR', "As one analyst told Reuters: this is Greg on his own.", 'quote_card', lines_=('"This is Greg', 'on his own."'), who='CATHY SEIFERT, CFRA, TO REUTERS')
B('i7', 'TRADER_A', "Berkshire without Buffett.", 'trading', green=True)
B('i8', 'TRADER_B', "Same companies. Same cash.", 'trading', green=True)
B('i9', 'TRADER_A', "So what's missing?", 'trading', green=True)
B('i10', 'TRADER_B', "The phone calls.", 'trading', green=True, fx=[(1.0, 'rimshot', 0.45)])
B('i11', 'NAR', "For decades, when a family wanted to sell their company, or a bank needed rescue money in a crisis, they called one man in Omaha.", 'phone_omaha', fx=[(0.1, 'ring', 0.5)])
B('i12', 'NAR', "That call now goes to a sixty-four year old engineer of power plants and pipelines. Investors will learn what that is worth.", 'snow_bottom', who='abel')

# ====================================================================== CH9
CARD('ch9', 'WET SNOW, LONG HILL')
B('j1', 'NAR', "Back to the boy who sold too early, for a five dollar profit.", 'broker', mode='regret')
B('j2', 'NAR', "He spent the rest of his life doing the opposite: buying good things, and waiting.", 'snow_roll')
B('j3', 'NAR', "He once described life like a snowball. The important thing, he said, is finding wet snow and a really long hill.", 'hero')
B('j4', 'NAR', "He found both. Then he gave most of the snow away.", 'giving')
PUNCH('j5', [("The hill is still there.", WH), ("Now we find out if the snow was him.", YEL_)])


# ====================================================================== build
L = [(i, spk, t, tts, kw.get('gap', 0.3 if spk == 'CARD' else (0.12 if spk == 'NAR' else 0.08))) for i, spk, t, tts, sc, kw in BEATS]
SH = Show(HERE, L, VOICES, 'buffett_worst_investment.mp4', card_len=1.4, part_label='MINDSCOPE')
T = SH.T
talk = lambda s: SH.talk(s, E.TNOW)
LEFT = ('TRADER_A', 'NEIGHBOUR_A', 'WORKER_A', 'CLERK', 'SAVER')
SCN = {
    'trading': lambda c, k, tg, **kw: trading(c, k, tg, talk=talk, tick_text=kw.pop('tick_text', 'BRK.B   S&P 500   DOW'), **kw),
    'living': lambda c, k, tg, **kw: living(c, k, tg, talk=talk),
    'porch': lambda c, k, tg, **kw: porch(c, k, tg, talk=talk),
    'mill_workers': lambda c, k, tg, **kw: mill_workers(c, k, tg, talk=talk),
    'counter': lambda c, k, tg, **kw: counter(c, k, tg, talk=talk),
}
SKIT_CAM = {'porch': {'L': (420, 620, 1.3), 'R': (1500, 620, 1.3)}, 'counter': {'L': (560, 600, 1.3), 'R': (1100, 600, 1.3)},
            'living': {'L': (680, 600, 1.35), 'R': (1240, 600, 1.35)}, 'trading': {'L': (680, 600, 1.35), 'R': (1240, 600, 1.35)},
            'mill_workers': {'L': (700, 620, 1.3), 'R': (1240, 620, 1.3)}}
AMB = {'trading': 'office', 'living': 'living', 'porch': 'living', 'mill': 'office', 'mill_workers': 'office', 'candy': 'shop', 'counter': 'shop',
       'umbrella': 'none', 'omaha_meeting': 'crowd', 'paper_route': 'none', 'farm_pinball': 'room', 'snow_roll': 'winter', 'snow_two': 'winter',
       'snow_bottom': 'winter', 'hero': 'winter', 'bench': 'forest', 'typed': None, 'skiers': 'winter'}


def draw_beat(fn, kw, lid, typed_=False):
    args = {k: v for k, v in kw.items() if k not in ('gap', 'fx', 'shake', 'cam')}
    def draw(c, t, tg):
        a, b = T[lid]; k = clamp((tg - a) / max(0.2, b - a))
        fn(c, k, tg, **args)
        screen(c)
        if not typed_: vignette(c, 0.4)
        SH.caption(c, tg)
    return draw


SCENES = []
for n, (i, spk, t, tts, sc, kw) in enumerate(BEATS):
    a = 0.0 if n == 0 else (T[i][0] - (0.0 if spk == 'CARD' else 0.12))
    b = (T[BEATS[n + 1][0]][0] - (0.0 if BEATS[n + 1][1] == 'CARD' else 0.12)) if n + 1 < len(BEATS) else SH.END
    if spk == 'CARD':
        SCENES.append(Scene('card', a, b, SH.card(i), [(a, b, (960, 540, 1.0), (960, 540, 1.04), smooth)])); SH.sfx(a, 'whoosh', 0.6); continue
    typed_ = sc == 'typed'
    fn = typed(kw['rows']) if typed_ else (SCN.get(sc) or globals()[sc])
    if spk != 'NAR':
        cx, cy, z = SKIT_CAM.get(sc, {'L': (680, 600, 1.35), 'R': (1240, 600, 1.35)})['L' if spk in LEFT else 'R']
        shots = [(a, b, (cx, cy, z), (cx + 6, cy - 4, z * 1.03), smooth)]
    else:
        cx, cy, z = kw.get('cam', (960, 540, 1.0))
        if b - a > 6.5 and not typed_:
            m = (a + b) / 2
            shots = [(a, m, (cx, cy, z), (cx + 10, cy - 6, z * 1.04), smooth), (m, b, (cx, cy - 40, z * 1.16), (cx + 12, cy - 46, z * 1.2), smooth)]
        else:
            shots = [(a, b, (cx, cy, z), (cx + 10, cy - 6, z * 1.06), smooth)]
    enter = 'fade' if n > 0 and BEATS[n - 1][1] == 'CARD' else 'cut'
    SCENES.append(Scene(sc, a, b, draw_beat(fn, kw, i, typed_), shots, enter=enter))
    amb = AMB.get(sc, 'office')
    if amb: SH.AMBI.append((a, b, amb, 1.0))
    s0, s1 = T[i]
    for frac, name, g in kw.get('fx', []): SH.sfx(s0 + frac * (s1 - s0), name, g)
    if 'shake' in kw: E.SHAKES.append((s0 + kw['shake'][0] * (s1 - s0), kw['shake'][1]))
    if typed_:
        nch = sum(len(r[0]) for r in kw['rows'])
        for q in range(0, nch, 2): SH.sfx(s0 + (q / nch) / 1.25 * (s1 - s0), 'tick', 0.3)


def stills_times():
    return [T[i][0] + 0.7 * (T[i][1] - T[i][0]) for i, spk, *_ in BEATS if spk != 'CARD']


if __name__ == '__main__':
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=771, bpm=88), audition_args=('NAR', NAR_CANDIDATES))
