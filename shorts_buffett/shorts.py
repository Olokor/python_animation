"""
MINDSCOPE SHORTS 1-7  (from "Warren Buffett's Worst Investment Made Him a Trillion")   9:16, 1080x1920, ~45-55 s each
Every short: hook banner on screen from frame 1, one action scene per sentence, a typed punch card, and a COMMENT WAR
question at the end (fair A/B, no answer given). Real people never speak; skits use generic characters.
Figures as of 8-9 December 2026 - sources in shorts_script.md.

Usage:
  python shorts.py s1 all        voice + render + mix one short  -> s1/short1_12_cents.mp4 (+ .srt)
  python shorts.py all all       all seven
  python shorts.py s3 cover      cover image (the first frame) -> s3/cover.png
  python shorts.py s3 stills     one still per beat into s3/stills/
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine as E
from engine import *
from lively import *
from buffett_scenes import *
from vshorts import VShort

VOICES = {'NAR': ('en-US-ChristopherNeural', '+6%', '+0Hz'),
          'TRADER_A': ('en-US-EricNeural', '+6%', '+0Hz'), 'TRADER_B': ('en-US-MichelleNeural', '+6%', '+0Hz'),
          'NEIGHBOUR_A': ('en-US-RogerNeural', '+2%', '+0Hz'), 'NEIGHBOUR_B': ('en-US-AriaNeural', '+4%', '+0Hz'),
          'CUSTOMER': ('en-AU-WilliamNeural', '+4%', '+0Hz'), 'CLERK': ('en-US-AriaNeural', '+4%', '+0Hz'),
          'SAVER': ('en-AU-WilliamNeural', '+4%', '+0Hz'), 'ANALYST': ('en-US-MichelleNeural', '+4%', '+0Hz')}
WH = (1, 1, 1); YL = rgb('#ffd84a')
R = lambda: [(1.0, 'rimshot', 0.45)]


def lookup(name, talk):
    sk = {'trading': lambda c, k, tg, **kw: trading(c, k, tg, talk=talk, tick_text=kw.pop('tick_text', 'BRK.B   S&P 500   DOW'), **kw),
          'living': lambda c, k, tg, **kw: living(c, k, tg, talk=talk),
          'porch': lambda c, k, tg, **kw: porch(c, k, tg, talk=talk),
          'counter': lambda c, k, tg, **kw: counter(c, k, tg, talk=talk)}
    if name in ('typed', 'debate'): return None
    return sk.get(name) or globals()[name]


def make(sid):
    BEATS = []
    def B(i, spk, t, scene, tts=None, **kw): BEATS.append((i, spk, t, tts, scene, kw))
    def PUNCH(i, rows, tts=None): B(i, 'NAR', ' '.join(r[0] for r in rows), 'typed', tts, rows=rows, gap=0.3)
    def WAR(i, spoken, q, a_, b_): B(i, 'NAR', spoken, 'debate', q=q, a_=a_, b_=b_, gap=0.6)

    if sid == 's1':
        title = [('12.5 CENTS COST HIM', WH), ('$200 BILLION', YL)]; out = 'short1_12_cents.mp4'
        B('1', 'NAR', "Warren Buffett once lost two hundred billion dollars over twelve and a half cents.", 'mill', mode='blunder', fx=[(0.4, 'thud', 1.0)], shake=(0.42, 20))
        B('2', 'NAR', "In 1964 he owned shares of a dying textile mill called Berkshire Hathaway.", 'mill', "In nineteen sixty-four he owned shares of a dying textile mill called Berkshire Hathaway.", mode='dying')
        B('3', 'NAR', "Its boss agreed to buy them back at eleven dollars and fifty cents each.", 'letters', fx=[(0.6, 'clap', 0.4)])
        B('4', 'NAR', "Then the official offer arrived. Eleven and three eighths. Twelve and a half cents less.", 'letters', fx=[(0.4, 'whoosh', 0.5), (0.8, 'buzz', 0.7)])
        B('5', 'NAR', "Buffett was furious. So instead of selling, he bought the whole company.", 'mill', mode='buy', fx=[(0.5, 'rustle', 0.6)])
        B('6', 'NAR', "And pushed the boss out.", 'mill', mode='fire', fx=[(0.4, 'slide', 0.6)])
        B('7', 'NAR', "The mill lost money for twenty years.", 'mill', mode='dying', fx=[(0.5, 'groan', 0.4)])
        B('8', 'NAR', "In 2010 he said that revenge cost him about two hundred billion dollars.", 'mill', "In twenty ten he said that revenge cost him about two hundred billion dollars.",
          mode='blunder', fx=[(0.35, 'thud', 0.9)])
        PUNCH('9', [("Revenge is expensive.", WH), ("Even for Buffett.", YL)])
        B('10', 'NAR', "But the shell he kept became a company worth about one point two trillion dollars.", 'museum_snow', price='$1.2T', sub='THE SHELL, TODAY', fx=[(0.6, 'chime', 0.6)])
        WAR('11', "So, was it his worst mistake, or his luckiest accident?", 'WORST MISTAKE OR LUCKIEST ACCIDENT?', 'WORST MISTAKE', 'LUCKIEST ACCIDENT')

    elif sid == 's2':
        title = [('HE SOLD AT $40.', WH), ('IT HIT $202.', YL)]; out = 'short2_sold_too_early.mp4'
        B('1', 'NAR', "At eleven years old, Warren Buffett bought his first stock.", 'broker', mode='buy', fx=[(0.5, 'cash', 0.6)])
        B('2', 'NAR', "Three shares of an oil company, Cities Service, at thirty-eight dollars each.", 'broker', mode='buy')
        B('3', 'NAR', "Within weeks, it dropped to twenty-seven.", 'broker', mode='drop', fx=[(0.4, 'slide', 0.6)])
        B('4', 'NAR', "His older sister had gone in with him. She was not happy.", 'broker', mode='drop', fx=[(0.6, 'groan', 0.4)])
        B('5', 'NAR', "When it climbed back to forty, he sold. Five dollars profit.", 'broker', mode='sell', fx=[(0.5, 'ding', 0.6)])
        B('6', 'NAR', "Then it kept climbing. All the way to two hundred and two dollars.", 'broker', mode='regret', fx=[(0.3, 'sweep', 0.6), (0.75, 'trombone', 0.5)], shake=(0.75, 12))
        B('7', 'TRADER_A', "I sold at forty.", 'trading', green=True)
        B('8', 'TRADER_B', "And now?", 'trading', green=True)
        B('9', 'TRADER_A', "Two hundred and two.", 'trading', green=True, mood={'A': 'shocked'})
        B('10', 'TRADER_B', "So you learned patience. Expensively.", 'trading', green=True, fx=R())
        B('11', 'NAR', "He spent the next eighty years doing the opposite: buying good things, and waiting.", 'waiting', fx=[(0.5, 'swish', 0.5)])
        PUNCH('12', [("The money is made", WH), ("in the waiting.", YL)])
        WAR('13', "Be honest. Would you have sold at forty?", 'WOULD YOU HAVE SOLD AT $40?', 'YES, TAKE THE PROFIT', 'NO, HOLD FOREVER')

    elif sid == 's3':
        title = [("BUFFETT INVESTED", WH), ("OTHER PEOPLE'S MONEY", YL)]; out = 'short3_float.mp4'
        B('1', 'NAR', "Warren Buffett's secret weapon was the most boring business on Earth. Insurance.", 'umbrella', mode='pay', fx=[(0.6, 'pop', 0.5)])
        B('2', 'NAR', "Customers pay you today.", 'umbrella', mode='pay', fx=[(0.2, 'cash', 0.4), (0.5, 'cash', 0.4), (0.8, 'cash', 0.4)])
        B('3', 'NAR', "Claims arrive later. Sometimes years later.", 'umbrella', mode='rain', fx=[(0.3, 'whoosh', 0.4)])
        B('4', 'NAR', "In between, that money sits with you. It's called the float.", 'umbrella', mode='invest', fx=[(0.5, 'pop', 0.6)])
        B('5', 'NAR', "And you're allowed to invest it.", 'umbrella', mode='invest', fx=[(0.3, 'chime', 0.5)])
        B('6', 'CUSTOMER', "So I pay you now?", 'counter')
        B('7', 'CLERK', "Yes.", 'counter')
        B('8', 'CUSTOMER', "And until something goes wrong?", 'counter')
        B('9', 'CLERK', "A man in Omaha buys stocks with it.", 'counter', fx=R())
        B('10', 'NAR', "In 1967, Berkshire bought a small insurer for eight point six million dollars. It came with about twenty million of float.", 'float_growth',
          "In nineteen sixty-seven, Berkshire bought a small insurer for eight point six million dollars. It came with about twenty million of float.", grow=False)
        B('11', 'NAR', "By September 2026, Berkshire's float was about a hundred and seventy-eight billion dollars.", 'float_growth',
          "By September twenty twenty-six, Berkshire's float was about a hundred and seventy-eight billion dollars.", fx=[(0.3, 'sweep', 0.6), (0.75, 'chime', 0.6)])
        B('12', 'NAR', "The catch: if claims cost more than the premiums, the float stops being free.", 'umbrella', mode='rain')
        PUNCH('13', [("Most investors use their own money.", WH), ("He used everyone's.", YL)])
        WAR('14', "So is the float genius, or a loophole?", 'IS THE FLOAT GENIUS OR A LOOPHOLE?', 'GENIUS', 'A LOOPHOLE')

    elif sid == 's4':
        title = [('A $25M CANDY SHOP', WH), ('MADE $2 BILLION+', YL)]; out = 'short4_candy.mp4'
        B('1', 'NAR', "In 1972, Warren Buffett paid twenty-five million dollars for a chocolate company.", 'candy',
          "In nineteen seventy-two, Warren Buffett paid twenty-five million dollars for a chocolate company.", fx=[(0.5, 'pop', 0.5)])
        B('2', 'NAR', "See's Candies, in California.", 'candy')
        B('3', 'NAR', "Customers loved it so much they kept buying, even as the price went up every single year.", 'candy', fx=[(0.3, 'cash', 0.4), (0.6, 'cash', 0.4)])
        B('4', 'NAR', "Buffett said it has made more than two billion dollars of pretax profit.", 'cheque', amount='$2 BILLION+', title='FROM A $25M CANDY SHOP',
          fx=[(0.3, 'chime', 0.6)])
        B('5', 'NAR', "His partner Charlie Munger pushed the idea behind it. Pay a fair price for a wonderful business.", 'munger', fx=[(0.6, 'pop', 0.5)])
        B('6', 'NAR', "Then use its cash to buy the next one. The snowball picks up snow.", 'snow_roll', y0=1972, y1=1988, v0=25e6, v1=2e9, fx=[(0.4, 'slide', 0.5)])
        B('7', 'SAVER', "Twenty-five million for chocolate?", 'living')
        B('8', 'ANALYST', "Two billion back.", 'living')
        B('9', 'SAVER', "I'm in the wrong business.", 'living', fx=R())
        PUNCH('10', [("Raise the price.", WH), ("Keep the customers.", YL)])
        WAR('11', "Raising prices every single year. Smart business, or greedy?", 'RAISING PRICES EVERY YEAR?', 'SMART BUSINESS', 'JUST GREEDY')

    elif sid == 's5':
        title = [('$93,000 AN HOUR', YL), ('FOR DOING NOTHING', WH)]; out = 'short5_cola.mp4'
        B('1', 'NAR', "In 1988, after a stock market crash, Warren Buffett bought shares of Coca-Cola.", 'soda',
          "In nineteen eighty-eight, after a stock market crash, Warren Buffett bought shares of Coca-Cola.", fx=[(0.5, 'pop', 0.5)])
        B('2', 'NAR', "Cost: about one point three billion dollars.", 'soda', fx=[(0.4, 'cash', 0.5)])
        B('3', 'NAR', "He never sold a single share.", 'soda')
        B('4', 'NAR', "In 1994, the yearly dividend was seventy-five million dollars.", 'soda', "In nineteen ninety-four, the yearly dividend was seventy-five million dollars.", fx=[(0.4, 'tick', 0.5)])
        B('5', 'NAR', "In 2025, it was eight hundred and sixteen million.", 'soda', "In twenty twenty-five, it was eight hundred and sixteen million.", fx=[(0.5, 'cash', 0.6)])
        B('6', 'NAR', "That's about ninety-three thousand dollars an hour.", 'vending', label='$93K / HOUR', fx=[(0.4, 'cash', 0.6)], shake=(0.45, 10))
        B('7', 'NAR', "Every hour. Every day. Including while he slept.", 'vending', label='$93K / HOUR', night=True)
        B('8', 'SAVER', "How much work did he do for it?", 'living')
        B('9', 'ANALYST', "None.", 'living')
        B('10', 'SAVER', "And how much do I get for doing nothing?", 'living')
        B('11', 'ANALYST', "Also none.", 'living', fx=R())
        PUNCH('12', [("Buy once.", WH), ("Get paid every year.", YL)])
        WAR('13', "So which team are you on? Dividends, or growth?", 'DIVIDEND STOCKS OR GROWTH STOCKS?', 'DIVIDENDS', 'GROWTH')

    elif sid == 's6':
        title = [('SAME $1,000:', WH), ('$461K vs $61 MILLION', YL)]; out = 'short6_compounding.mp4'
        B('1', 'NAR', "This is the number that made Warren Buffett a legend.", 'snow_two', fx=[(0.3, 'sweep', 0.5)])
        B('2', 'NAR', "From 1965 to 2025, Berkshire's share price grew about nineteen point seven percent a year.", 'snow_two',
          "From nineteen sixty-five to twenty twenty-five, Berkshire's share price grew about nineteen point seven percent a year.")
        B('3', 'NAR', "The S&P 500, with dividends, about ten and a half.", 'snow_two', "The S and P five hundred, with dividends, about ten and a half.")
        B('4', 'NAR', "A thousand dollars in the index became about four hundred and sixty thousand.", 'snow_two', fx=[(0.6, 'ding', 0.5)])
        B('5', 'NAR', "In Berkshire? About sixty-one million.", 'cheque', amount='$61,000,000', title='FROM $1,000 IN 1965', payee='YOU', fx=[(0.4, 'cash', 0.7)], shake=(0.45, 12))
        B('6', 'NAR', "The trick to check it: divide seventy-two by the growth rate. That's the years it takes to double.", 'doubling', fx=[(0.5, 'chalk', 0.5)])
        B('7', 'NAR', "About three point seven years. Sixty years is about sixteen doublings.", 'doubling', fx=[(0.3, 'plink', 0.4), (0.5, 'plink', 0.4), (0.8, 'chime', 0.6)])
        B('8', 'NAR', "To be fair, most of that gap was built before 2003. Since then, Berkshire has roughly matched the index.", 'fair_race',
          "To be fair, most of that gap was built before two thousand three. Since then, Berkshire has roughly matched the index.")
        PUNCH('9', [("The gap looks small.", WH), ("Time makes it huge.", YL)])
        WAR('10', "Could anyone ever repeat this today?", 'COULD ANYONE REPEAT THIS TODAY?', 'YES, SOMEONE WILL', 'NEVER AGAIN')

    elif sid == 's7':
        title = [('A BILLIONAIRE IN A', WH), ('$31,500 HOUSE', YL)]; out = 'short7_house.mp4'
        B('1', 'NAR', "Warren Buffett was one of the richest people on Earth.", 'hero', fx=[(0.2, 'whoosh', 0.5)])
        B('2', 'NAR', "He bought his house in Omaha in 1958, for thirty-one thousand five hundred dollars.", 'house',
          "He bought his house in Omaha in nineteen fifty-eight, for thirty-one thousand five hundred dollars.", fx=[(0.6, 'ding', 0.5)])
        B('3', 'NAR', "He lived there for the rest of his life.", 'house')
        B('4', 'NEIGHBOUR_A', "He could have bought the whole street.", 'porch')
        B('5', 'NEIGHBOUR_B', "He bought railways instead.", 'porch', fx=R())
        B('6', 'NAR', "In 2006, he promised to give almost all of his fortune away.", 'giving', "In two thousand six, he promised to give almost all of his fortune away.")
        B('7', 'NAR', "By 2025, five foundations had received Berkshire shares worth more than sixty billion dollars.", 'giving',
          "By twenty twenty-five, five foundations had received Berkshire shares worth more than sixty billion dollars.", fx=[(0.3, 'cash', 0.4), (0.6, 'cash', 0.4)])
        B('8', 'NAR', "His will sends about ninety-nine point five percent of what's left to charity.", 'cheque', amount='99.5%', title='OF HIS ESTATE, TO CHARITY',
          payee='THE WORLD', fx=[(0.4, 'thud', 0.6)])
        B('9', 'NAR', "He died on December first, 2026, at ninety-six.", 'bench', "He died on December first, twenty twenty-six, at ninety-six.", fx=[(0.2, 'chime', 0.4)])
        PUNCH('10', [("He made it slowly.", WH), ("He gave it away on purpose.", YL)])
        WAR('11', "Should billionaires give almost everything away?", 'SHOULD BILLIONAIRES GIVE IT ALL AWAY?', 'YES', "NO, IT'S THEIR MONEY")
    else:
        raise SystemExit('unknown short ' + sid)
    here = os.path.join(HERE, sid); os.makedirs(here, exist_ok=True)
    return VShort(here, title, BEATS, VOICES, out, dict(mood='warm', seed=700 + int(sid[1:]), bpm=92), lookup)


if __name__ == '__main__':
    sid = sys.argv[1] if len(sys.argv) > 1 else 'all'; cmd = sys.argv[2] if len(sys.argv) > 2 else 'all'
    ids = ['s%d' % n for n in range(1, 8)] if sid == 'all' else [sid]
    for s in ids:
        E.SHAKES.clear()
        make(s).run(cmd, os.path.abspath(__file__), s)
