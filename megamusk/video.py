"""
MINDSCOPE - "WHY ELON CAN'T BE IN THE ROOM FOR HIS OWN $3.5 TRILLION MERGER"   (about 13 min, 1920x1080, lively cut)
FINGERPRINT: seed 242177873 | entry: the hero on a taped-together car-rocket | lens: the outsider (the man shut out of the room) |
structure: hook montage -> how we got here -> the conflict maths -> the process -> the split -> the vote -> why -> where it stands ->
callback | motifs: the CAR-ROCKET (built, taped, pulled apart) and the COMMITTEE DOOR he waits outside |
comparison worlds: a wedding, a pizza, a lemonade stand, a school vote | skit cast: wedding guests, traders, committee directors, a couple.
Hook built on the measured grammar: hero shot -> typed contradiction card by 2 s -> 2-3 s metaphor montage -> reversal -> punch -> skit -> question.
Figures as of 9 December 2026 (sources in script.md). Real people never speak invented lines; quotes are exact and attributed.

Usage:  python video.py all | audition | stills | render | mix | chapters        (QA: python qa_overlap.py)
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine as E
from engine import *
from toolkit import Show
from lively import *
from megamusk_scenes import *

VOICES = {'NAR': ('en-US-AndrewNeural', '+4%', '+0Hz'),
          'TRADER_A': ('en-US-EricNeural', '+6%', '+0Hz'), 'TRADER_B': ('en-US-MichelleNeural', '+6%', '+0Hz'),
          'GUEST_A': ('en-US-AriaNeural', '+4%', '+0Hz'), 'GUEST_B': ('en-US-RogerNeural', '+2%', '+0Hz'),
          'DIRECTOR_A': ('en-GB-RyanNeural', '+4%', '+0Hz'), 'DIRECTOR_B': ('en-US-JennyNeural', '+4%', '+0Hz'),
          'SAVER': ('en-AU-WilliamNeural', '+4%', '+0Hz'), 'ANALYST': ('en-GB-SoniaNeural', '+4%', '+0Hz')}
NAR_CANDIDATES = [('en-US-AndrewNeural', '+4%', '+0Hz'), ('en-US-ChristopherNeural', '+4%', '+0Hz'), ('en-GB-RyanNeural', '+4%', '+0Hz')]
YEL_ = rgb('#f4d35e'); WH = (1, 1, 1)

BEATS = []


def B(i, spk, text_, scene, tts=None, **kw): BEATS.append((i, spk, text_, tts, scene, kw))
def CARD(i, title): BEATS.append((i, 'CARD', title, None, None, {}))
def PUNCH(i, rows, spoken=None, tts=None):
    B(i, 'NAR', ' '.join(r[0] for r in rows) if spoken is None else spoken, 'typed', tts, rows=rows, gap=0.3, fx=[(0.0, 'thud', 0.5)])


R = lambda: [(1.0, 'rimshot', 0.45)]

# ====================================================================== HOOK
B('h1', 'NAR', "This is Elon.", 'carrocket', mode='hero', gap=0.05, fx=[(0.0, 'whoosh', 0.6)])
PUNCH('h2', [("His two biggest companies might become one.", WH), ("And he's not allowed in the room.", YEL_)],
      tts="His two biggest companies might become one. And he's not allowed in the room.")
B('h3', 'NAR', "In June, SpaceX sold shares to the public for the first time.", 'ipo_bell', mode='price', fx=[(0.4, 'ding', 0.6)])
B('h4', 'NAR', "It was the biggest stock market debut in history.", 'ipo_bell', mode='climb', fx=[(0.3, 'sweep', 0.6), (0.7, 'applause', 0.5)])
B('h5', 'NAR', "Overnight, he became the first person reported to be worth a trillion dollars.", 'ipo_bell', mode='trillion', fx=[(0.4, 'chime', 0.6)])
B('h6', 'NAR', "Four months later, he confirmed Tesla and SpaceX were studying a merger.", 'carrocket', mode='build', fx=[(0.3, 'slide', 0.6), (0.7, 'clank', 0.6)], shake=(0.62, 12))
B('h7', 'NAR', "Together, worth about three and a half trillion dollars.", 'pizza_split', mode='whole', fx=[(0.4, 'pop', 0.7)])
B('h8', 'NAR', "But he owns a big piece of both companies.", 'both_sides', mode='intro', fx=[(0.4, 'pop', 0.5)])
B('h9', 'NAR', "So he's sitting on both sides of the table.", 'door', mode='twochairs', fx=[(0.3, 'thud', 0.5), (0.6, 'thud', 0.5)])
B('h10', 'NAR', "Which means the deal has to be made without him.", 'door', mode='outside', fx=[(0.5, 'thud', 0.6)])
PUNCH('h11', [("A $3.5 trillion deal.", WH), ("Negotiated by everyone except him.", YEL_)],
      tts="A three and a half trillion dollar deal. Negotiated by everyone except him.")
B('h12', 'GUEST_A', "Who's the father of the bride?", 'wedding')
B('h13', 'GUEST_B', "Elon.", 'wedding')
B('h14', 'GUEST_A', "And the father of the groom?", 'wedding')
B('h15', 'GUEST_B', "Also Elon. That's why he's not allowed to write the prenup.", 'wedding', fx=R())
B('h16', 'NAR', "So who decides? How do you split something this big? And why does he want it at all?", 'carrocket', mode='split', fx=[(0.3, 'boing', 0.4)])

# ====================================================================== CH1
CARD('ch1', 'THE RECORD BELL')
B('a1', 'NAR', "June twelfth, 2026. New York.", 'calendar_scene', "June twelfth, twenty twenty-six. New York.", month='JUN', day='12', year='2026', flips=3, fx=[(0.2, 'rustle', 0.6)])
B('a2', 'NAR', "SpaceX priced its shares at a hundred and thirty-five dollars each.", 'ipo_bell', mode='price', fx=[(0.5, 'ding', 0.5)])
B('a3', 'NAR', "It raised seventy-five billion dollars. The largest IPO ever.", 'cheque', fx=[(0.3, 'cash', 0.6)])
B('a4', 'NAR', "By the close, the stock was up nineteen percent, at about a hundred and sixty-one dollars.", 'ipo_bell', mode='climb', fx=[(0.4, 'sweep', 0.5)])
B('a5', 'NAR', "That valued the rocket company at around two point one trillion dollars.", 'flipboard', fx=[(0.2, 'tick', 0.4), (0.8, 'chime', 0.6)])
B('a6', 'NAR', "And only about four percent of the company was actually up for trading.", 'ownership', mode='float', fx=[(0.4, 'pop', 0.5)])
B('a7', 'TRADER_A', "I got some SpaceX.", 'trading', green=True, tick_text='SPCX +19%   TSLA')
B('a8', 'TRADER_B', "How much?", 'trading', green=True, tick_text='SPCX +19%   TSLA')
B('a9', 'TRADER_A', "Roughly one bolt.", 'trading', green=True, tick_text='SPCX +19%   TSLA', fx=R())
B('a10', 'NAR', "Months earlier, in February, SpaceX had bought Musk's AI company, xAI, which also owned the social network X.", 'xai_merge',
  tts="Months earlier, in February, SpaceX had bought Musk's A I company, x A I, which also owned the social network X.", mode='buy', fx=[(0.4, 'whoosh', 0.5), (0.7, 'clank', 0.5)])
B('a11', 'NAR', "So the rocket company is also an AI company, and a social media company.", 'xai_merge',
  "So the rocket company is also an A I company, and a social media company.", mode='stack', fx=[(0.2, 'pop', 0.4), (0.45, 'pop', 0.4), (0.7, 'pop', 0.4)])
B('a12', 'NAR', "And it still loses money. Last year it booked about eighteen point seven billion dollars of revenue, and no profit.", 'ledger', fx=[(0.6, 'chalk', 0.5)])
B('a13', 'NAR', "Investors paid around ninety times its yearly sales.", 'ledger')
B('a14', 'NAR', "Picture a lemonade stand that sells a hundred dollars a year. At that price, you'd pay nine thousand dollars to buy it.", 'lemonade',
  fx=[(0.3, 'ding', 0.4), (0.7, 'boing', 0.4)])
PUNCH('a15', [("They aren't paying for today.", WH), ("They're paying for Mars and AI in space.", YEL_)],
      tts="They aren't paying for today. They're paying for Mars and A I in space.")

# ====================================================================== CH2
CARD('ch2', 'TWO POCKETS')
B('b1', 'NAR', "Here's the whole problem in one picture.", 'both_sides', mode='intro')
B('b2', 'NAR', "Musk owns about forty-two percent of SpaceX.", 'ownership', mode='spacex', fx=[(0.4, 'pop', 0.5)])
B('b3', 'NAR', "His special class of shares carries ten votes each, so he controls more than eighty percent of the votes.", 'ownership', mode='spacex', fx=[(0.6, 'sweep', 0.5)])
B('b4', 'NAR', "At Tesla he owns about twenty percent, after exercising more than three hundred million options in June.", 'ownership', mode='tesla', fx=[(0.5, 'pop', 0.5)])
B('b5', 'NAR', "Now imagine SpaceX buys Tesla, paying with its own shares.", 'carrocket', mode='build', fx=[(0.6, 'clank', 0.5)])
B('b6', 'NAR', "Every extra dollar SpaceX pays goes to Tesla's owners.", 'both_sides', mode='pay', fx=[(0.3, 'cash', 0.4), (0.6, 'cash', 0.4)])
B('b7', 'NAR', "As a Tesla owner, Musk gets twenty cents of that dollar.", 'both_sides', mode='gain', fx=[(0.3, 'ding', 0.5)])
B('b8', 'NAR', "As a SpaceX owner, he loses forty-two cents of it.", 'both_sides', mode='lose', fx=[(0.3, 'buzz', 0.5)])
B('b9', 'NAR', "So on paper, every extra dollar paid for Tesla costs him about twenty-two cents.", 'both_sides', mode='net', fx=[(0.4, 'thud', 0.9)], shake=(0.42, 18))
B('b10', 'NAR', "And at this size, tiny changes are huge. Move the split by one percentage point, and thirty-five billion dollars changes hands.", 'pizza_split', mode='onepct',
  fx=[(0.4, 'pop', 0.6), (0.7, 'cash', 0.6)])
B('b11', 'NAR', "That's about a hundred dollars for every person in the United States.", 'pizza_split', mode='onepct')
B('b12', 'SAVER', "So on paper, he'd rather Tesla sold cheap?", 'living')
B('b13', 'ANALYST', "On paper. That's why he isn't in the room.", 'living')
B('b14', 'SAVER', "So who is?", 'living')
B('b15', 'ANALYST', "People whose whole job is making Tesla expensive.", 'living', fx=R())
B('b16', 'NAR', "To be fair, Musk says he supports a merger and has stepped back from the talks. Independent directors are negotiating.", 'door', mode='inside')
PUNCH('b17', [("Same man. Two pockets.", WH), ("Pulling opposite ways.", YEL_)])

# ====================================================================== CH3
CARD('ch3', 'THE ROOM')
B('c1', 'NAR', "October twentieth. SpaceX's third-quarter earnings call.", 'calendar_scene', "October twentieth. SpaceX's third quarter earnings call.",
  month='OCT', day='20', year='2026', flips=2)
B('c2', 'NAR', "An analyst asked about a merger with Tesla. Musk said both companies had formed special committees, at the request of shareholders.", 'speakerphone',
  quote=('"Both SpaceX and Tesla have formed', 'special committees"'), who='ELON MUSK, OCT 20, 2026', fx=[(0.2, 'ring', 0.4)])
B('c3', 'NAR', "A special committee is a small group of independent directors. People with no money riding on one side.", 'door', mode='inside')
B('c4', 'NAR', "They hire their own bankers and lawyers. And they can say no.", 'door', mode='no', fx=[(0.55, 'thud', 0.9)], shake=(0.55, 20))
B('c5', 'NAR', "Musk called himself a conflicted party. He described the process as an odd kabuki dance, and said this.", 'door', mode='outside')
B('c6', 'NAR', "I can't be in the conversation.", 'quote_card', lines_=('"I can\'t be in the conversation."',), who='ELON MUSK, OCT 20, 2026', gap=0.4)
B('c7', 'NAR', "Tesla's committee is led by its chair, Robyn Denholm.", 'door', mode='tesla')
B('c8', 'NAR', "SpaceX's committee has six independent directors.", 'door', mode='spacex')
B('c9', 'NAR', "Two days later, SpaceX filed its quarterly report. Buried inside was one sentence.", 'filing', hl=None, note='', fx=[(0.5, 'rustle', 0.5)])
B('c10', 'NAR', "Any deal needs approval from its committee, its board, and its controlling shareholder.", 'filing', note='WHO IS THAT?', fx=[(0.45, 'pop', 0.6)])
B('c11', 'NAR', "The controlling shareholder is Musk.", 'door', mode='key', label='CONTROLLING SHAREHOLDER', fx=[(0.5, 'ding', 0.6)])
B('c12', 'DIRECTOR_A', "So we negotiate without him.", 'committee_talk')
B('c13', 'DIRECTOR_B', "Correct.", 'committee_talk')
B('c14', 'DIRECTOR_A', "And then he signs off on it.", 'committee_talk')
B('c15', 'DIRECTOR_B', "Also correct. He's out in the hallway. Holding the key.", 'committee_talk', fx=R())
PUNCH('c16', [("He can't negotiate it.", WH), ("He can still veto it.", YEL_)])

# ====================================================================== CH4
CARD('ch4', 'ONE GIANT PIZZA')
B('d1', 'NAR', "So how do you merge two giants? Reports describe a few options.", 'news', head=('SPACEX COULD BUY TESLA', 'OR A NEW PARENT FOR BOTH'), sub='REPORTED OPTIONS',
  fx=[(0.3, 'rustle', 0.6)])
B('d2', 'NAR', "SpaceX could buy Tesla in an all-stock deal. Tesla owners would swap their shares for SpaceX shares.", 'swap', mode='spacex_buys', fx=[(0.3, 'whoosh', 0.5)])
B('d3', 'NAR', "Or both companies could sit under one brand new parent.", 'swap', mode='parent', fx=[(0.3, 'pop', 0.5)])
B('d4', 'NAR', "Either way, the number that matters is the exchange ratio. How many new shares each old share becomes.", 'pizza_split', mode='ratio')
B('d5', 'NAR', "Think of one giant pizza, worth three and a half trillion dollars.", 'pizza_split', mode='whole', fx=[(0.3, 'pop', 0.6)])
B('d6', 'NAR', "If SpaceX is worth about two trillion, and Tesla about one and a half, SpaceX owners get about fifty-seven percent of the slices. Tesla owners, about forty-three.", 'pizza_split',
  mode='split', fx=[(0.3, 'swish', 0.5), (0.7, 'swish', 0.5)])
B('d7', 'NAR', "But those values move every day. And each side will argue about the future.", 'pizza_split', mode='wobble')
B('d8', 'NAR', "Analysts expect SpaceX's revenue to jump from about forty-nine billion dollars this year to three hundred and thirty-six billion in 2028.", 'forecast',
  "Analysts expect SpaceX's revenue to jump from about forty-nine billion dollars this year to three hundred and thirty-six billion in twenty twenty-eight.", fx=[(0.4, 'sweep', 0.6)])
B('d9', 'NAR', "Tesla's car sales, meanwhile, fell for a second year in a row in 2025. Its profit dropped forty-six percent.", 'cars',
  "Tesla's car sales, meanwhile, fell for a second year in a row in twenty twenty-five. Its profit dropped forty-six percent.", fx=[(0.6, 'slide', 0.5)])
B('d10', 'NAR', "But Tesla's investors are betting on robotaxis and humanoid robots.", 'robots', fx=[(0.2, 'pop', 0.4), (0.4, 'pop', 0.4), (0.6, 'pop', 0.4)])
B('d11', 'TRADER_A', "Fifty-seven, forty-three.", 'trading', tick_text='SPCX   TSLA   MERGER?')
B('d12', 'TRADER_B', "Says who?", 'trading', tick_text='SPCX   TSLA   MERGER?')
B('d13', 'TRADER_A', "Today's stock prices.", 'trading', tick_text='SPCX   TSLA   MERGER?')
B('d14', 'TRADER_B', "And tomorrow?", 'trading', tick_text='SPCX   TSLA   MERGER?')
B('d15', 'TRADER_A', "Tomorrow we argue again.", 'trading', tick_text='SPCX   TSLA   MERGER?', fx=R())
B('d16', 'NAR', "Then there's control. SpaceX shares come in two classes, and Musk's class carries ten votes per share.", 'votes_meter', mode='classes',
  fx=[(0.5, 'tick', 0.4), (0.6, 'tick', 0.4), (0.7, 'tick', 0.4)])
B('d17', 'NAR', "Tesla shares get one vote each. In a SpaceX takeover, Tesla's owners would move into a company he controls.", 'votes_meter', mode='move')
PUNCH('d18', [("More slices of the future.", WH), ("Less say over it.", YEL_)])

# ====================================================================== CH5
CARD('ch5', 'HALF OF EVERY SHARE')
B('e1', 'NAR', "Even if both committees agree, Tesla's owners get a vote.", 'vote_hall', mode='line')
B('e2', 'NAR', "And the bar is high. A merger needs a majority of all Tesla shares that exist. Not just most of the votes cast.", 'vote_hall', mode='line', fx=[(0.5, 'thud', 0.6)])
B('e3', 'NAR', "Musk himself called it quite a high hurdle.", 'quote_card', lines_=('"quite a high hurdle"',), who='ELON MUSK, ON THE TESLA VOTE')
B('e4', 'NAR', "Here's why. A share that never votes counts the same as a no.", 'vote_hall', mode='grey', fx=[(0.6, 'buzz', 0.5)])
B('e5', 'NAR', "Imagine a class election where every student who stays home counts as a vote against.", 'school_vote', fx=[(0.6, 'boing', 0.4)])
B('e6', 'NAR', "Musk's roughly twenty percent fills the first part of the jar.", 'vote_hall', mode='musk', fx=[(0.3, 'pour', 0.5)])
B('e7', 'NAR', "The other thirty percent has to come from millions of other owners. Many hold a few shares in an app.", 'vote_hall', mode='crowd', fx=[(0.5, 'pour', 0.5)])
B('e8', 'NAR', "That's why a new program matters. Tesla won approval from the US securities regulator to let small investors vote with the board automatically.", 'autovote',
  "That's why a new program matters. Tesla won approval from the U S securities regulator to let small investors vote with the board automatically.", fx=[(0.45, 'click', 0.6)])
B('e9', 'NAR', "People who sign up choose what it covers. One option includes mergers.", 'autovote')
B('e10', 'NAR', "Supporters call it a way to give small investors a voice. Critics say it makes it easier for the board to win.", 'two_signs')
B('e11', 'SAVER', "Wait. My app can vote for me?", 'living')
B('e12', 'ANALYST', "Only if you switched it on.", 'living')
B('e13', 'SAVER', "Did I?", 'living')
B('e14', 'ANALYST', "That's a very good question.", 'living', fx=R())
B('e15', 'NAR', "One more twist. Both companies moved their legal homes from Delaware to Texas.", 'moving_vans', fx=[(0.3, 'slide', 0.5)])
B('e16', 'NAR', "Texas law makes it harder to sue directors. And in an all-stock deal with SpaceX, Tesla owners would likely lose the right to ask a court for a higher price.", 'courtroom',
  mode='texas', fx=[(0.3, 'gavel', 0.6)])
B('e17', 'NAR', "Last time Tesla bought a company tied to Musk, SolarCity in 2016, the lawsuit lasted seven years.", 'courtroom',
  "Last time Tesla bought a company tied to Musk, SolarCity in twenty sixteen, the lawsuit lasted seven years.", mode='solarcity', fx=[(0.6, 'gavel', 0.6)])
B('e18', 'NAR', "Tesla won in the end, in 2023.", 'courtroom', "Tesla won in the end, in twenty twenty-three.", mode='won', fx=[(0.35, 'thud', 0.8)], shake=(0.36, 16))
PUNCH('e19', [("Half of every share.", WH), ("Even the sleeping ones.", YEL_)])

# ====================================================================== CH6
CARD('ch6', 'WHY BOTHER?')
B('f1', 'NAR', "So why merge at all? Musk's answer comes down to chips, robots and AI.", 'terafab', "So why merge at all? Musk's answer comes down to chips, robots and A I.", mode='full')
B('f2', 'NAR', "In March, Tesla and SpaceX announced Terafab, a joint chip factory in Austin, Texas.", 'terafab', mode='build', fx=[(0.3, 'clank', 0.5), (0.6, 'clank', 0.5)])
B('f3', 'NAR', "The goal: chips with a terawatt of computing power every year.", 'terafab', mode='tw', fx=[(0.4, 'chime', 0.5)])
B('f4', 'NAR', "In his words: we either build the Terafab, or we don't have the chips.", 'quote_card',
  lines_=('"We either build the Terafab,', 'or we don\'t have the chips."'), who='ELON MUSK, MARCH 2026')
B('f5', 'NAR', "He said about eighty percent of that computing would go to space.", 'terafab', mode='split', fx=[(0.3, 'whoosh', 0.5)])
B('f6', 'NAR', "SpaceX has asked US regulators to let it launch up to one million data-center satellites.", 'satellites',
  "SpaceX has asked U S regulators to let it launch up to one million data center satellites.", fx=[(0.5, 'sweep', 0.6)])
B('f7', 'NAR', "The idea: run AI in orbit, powered by sunlight.", 'satellites', "The idea: run A I in orbit, powered by sunlight.", mode='sun', fx=[(0.4, 'chime', 0.5)])
B('f8', 'NAR', "Tesla's cars and robots need the same chips. One company could plan it all.", 'terafab', mode='cars')
B('f9', 'NAR', "The money is already tangled. In January, Tesla agreed to invest two billion dollars in xAI.", 'xai_merge',
  "The money is already tangled. In January, Tesla agreed to invest two billion dollars in x A I.", mode='tesla2b', fx=[(0.4, 'cash', 0.6)])
B('f10', 'NAR', "Weeks later SpaceX bought xAI, and Tesla's stake turned into SpaceX shares.", 'xai_merge',
  "Weeks later SpaceX bought x A I, and Tesla's stake turned into SpaceX shares.", mode='convert', fx=[(0.5, 'thud', 0.7)], shake=(0.52, 14))
B('f11', 'TRADER_A', "So Tesla owns a bit of SpaceX.", 'trading', tick_text='TSLA   SPCX   xAI')
B('f12', 'TRADER_B', "And SpaceX might buy all of Tesla.", 'trading', tick_text='TSLA   SPCX   xAI')
B('f13', 'TRADER_A', "So who owns who?", 'trading', tick_text='TSLA   SPCX   xAI')
B('f14', 'TRADER_B', "Ask the committee. Not him.", 'trading', tick_text='TSLA   SPCX   xAI', fx=R())
B('f15', 'NAR', "Critics see a risk. Tesla makes a profit. SpaceX still loses money. Tesla owners would be swapping one for the other.", 'scales', fx=[(0.6, 'thud', 0.5)])
B('f16', 'NAR', "Fans see one company with rockets, AI, chips and robots, worth more together than apart.", 'carrocket',
  "Fans see one company with rockets, A I, chips and robots, worth more together than apart.", mode='build', label='WORTH MORE TOGETHER?')
PUNCH('f17', [("Same pizza.", WH), ("Two very different forecasts.", YEL_)])

# ====================================================================== CH7
CARD('ch7', 'DECEMBER 3')
B('g1', 'NAR', "December third. Tesla's annual meeting, at its factory in Austin.", 'calendar_scene', month='DEC', day='3', year='2026', flips=2)
B('g2', 'NAR', "Investors hoped for news about the deal.", 'meeting_stage', mode='crowd', fx=[(0.4, 'crowd', 0.5)])
B('g3', 'NAR', "Instead, chair Robyn Denholm said the merger was not on the agenda, and there would be no questions about it.", 'meeting_stage', mode='sign', fx=[(0.6, 'thud', 0.5)])
B('g4', 'NAR', "Her words: while we are making progress, we have not yet reached agreement.", 'quote_card',
  lines_=('"While we are making progress,', 'we have not yet reached agreement"'), who='ROBYN DENHOLM, DEC 3, 2026')
B('g5', 'NAR', "Two big proxy advisers had urged shareholders to vote against her re-election. She was re-elected anyway.", 'filing', title='TESLA DIRECTOR VOTE, DEC 3',
  lines_=('Robyn Denholm', 'Elon Musk', 'JB Straubel'), hl=0, note='RE-ELECTED', col='#7fe08a', fx=[(0.6, 'ding', 0.6)])
B('g6', 'NAR', "Bloomberg had reported in November that a deal could come as soon as December.", 'news', head=('DEAL COULD COME', 'AS SOON AS DECEMBER'), sub='BLOOMBERG REPORT, NOV 2026')
B('g7', 'NAR', "On the prediction market Polymarket, bettors put the odds of an announcement this year at thirty-six percent.", 'odds_board', mode='2026', fx=[(0.6, 'ding', 0.4)])
B('g8', 'NAR', "By the end of 2027? Ninety percent.", 'odds_board', "By the end of twenty twenty-seven? Ninety percent.", mode='both', fx=[(0.5, 'chime', 0.5)])
B('g9', 'NAR', "And Musk can't sell his SpaceX shares until June 2027 anyway. They're locked up after the IPO.", 'lockbox',
  "And Musk can't sell his SpaceX shares until June twenty twenty-seven anyway. They're locked up after the I P O.", fx=[(0.4, 'clank', 0.6)])
PUNCH('g10', [("No deal yet.", WH), ("Two committees. And a clock.", YEL_)])

# ====================================================================== CH8
CARD('ch8', 'THE HALLWAY')
B('j1', 'NAR', "So, can Elon Musk merge his own companies?", 'door', mode='outside')
B('j2', 'NAR', "Not alone. It takes two committees, two boards, and more than half of every Tesla share in existence.", 'vote_hall', mode='all')
B('j3', 'NAR', "And the number to watch isn't the three and a half trillion. It's the slice.", 'pizza_split', mode='split')
B('j4', 'NAR', "Every percentage point is thirty-five billion dollars.", 'pizza_split', mode='onepct', fx=[(0.4, 'cash', 0.6)])
B('j5', 'NAR', "Right now that slice is being argued over in a room he can't enter.", 'door', mode='inside')
B('j6', 'NAR', "When that door opens, Tesla's owners will finally see the price.", 'door', mode='open', fx=[(0.3, 'creak', 0.5)])
PUNCH('j7', [("He built both machines.", WH), ("Someone else decides how they're joined.", YEL_)])

# ====================================================================== build
L = [(i, spk, t, tts, kw.get('gap', 0.3 if spk == 'CARD' else (0.12 if spk == 'NAR' else 0.08))) for i, spk, t, tts, sc, kw in BEATS]
SH = Show(HERE, L, VOICES, 'megamusk_merger.mp4', card_len=1.4, part_label='MINDSCOPE')
T = SH.T
talk = lambda s: SH.talk(s, E.TNOW)
LEFT = ('TRADER_A', 'GUEST_A', 'DIRECTOR_A', 'SAVER')
SCN = {
    'trading': lambda c, k, tg, **kw: trading(c, k, tg, talk=talk, tick_text=kw.pop('tick_text', 'SPCX   TSLA   NASDAQ'), **kw),
    'living': lambda c, k, tg, **kw: living(c, k, tg, talk=talk),
    'wedding': lambda c, k, tg, **kw: wedding(c, k, tg, talk=talk),
    'committee_talk': lambda c, k, tg, **kw: committee_talk(c, k, tg, talk=talk),
}
SKIT_CAM = {'wedding': {'L': (620, 620, 1.3), 'R': (1300, 620, 1.3)}, 'committee_talk': {'L': (760, 620, 1.3), 'R': (1160, 620, 1.3)},
            'living': {'L': (680, 600, 1.35), 'R': (1240, 600, 1.35)}, 'trading': {'L': (680, 600, 1.35), 'R': (1240, 600, 1.35)}}
AMB = {'trading': 'office', 'living': 'living', 'wedding': 'crowd', 'committee_talk': 'office', 'door': 'office', 'ipo_bell': 'crowd',
       'meeting_stage': 'crowd', 'carrocket': 'none', 'satellites': 'none', 'lemonade': 'none', 'two_signs': 'none', 'moving_vans': 'none',
       'cars': 'none', 'terafab': 'none', 'typed': None}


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
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='tense', seed=242, bpm=96), audition_args=('NAR', NAR_CANDIDATES))
