"""
MINDSCOPE - "THE $9.6 BILLION TRADER WITH $10,000 IN THE BANK"   (about 12 min, 1920x1080, lively cut)
FINGERPRINT: seed 126646062 | entry: a document (the invoice) | lens: the lenders who paid for paper |
structure: three-act investigation (how it worked -> how it cracked -> who pays) | motif: the PAPER SHIP (iron ore ship whose hull is an invoice) |
comparison worlds: a pawn shop IOU, a restaurant receipt, a salary with 10 cents saved | skit cast: bankers, a pawn shop, traders, a couple |
NEW SAUCE: three "COMMENT WAR" cards - fair two-sided questions viewers will argue about (no answer given, no one is defamed).
LEGAL CARE: every claim is attributed and called alleged; Radiant World denies wrongdoing; no charges had been announced; the founder is
named once as a fact of the court ruling and never drawn or given words.
Figures as of 9 December 2026 (sources in script.md).

Usage:  python video.py all | audition | stills | render | mix | chapters        (QA: python qa_overlap.py)   Thumbnail: python thumb.py
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine as E
from engine import *
from toolkit import Show
from lively import *
from radiant_scenes import *

VOICES = {'NAR': ('en-GB-RyanNeural', '+4%', '+0Hz'),
          'TRADER_A': ('en-US-EricNeural', '+6%', '+0Hz'), 'TRADER_B': ('en-US-MichelleNeural', '+6%', '+0Hz'),
          'BANKER_A': ('en-US-GuyNeural', '+4%', '+0Hz'), 'BANKER_B': ('en-GB-SoniaNeural', '+4%', '+0Hz'),
          'CUSTOMER': ('en-AU-WilliamNeural', '+4%', '+0Hz'), 'PAWNBROKER': ('en-US-RogerNeural', '+2%', '+0Hz'),
          'SAVER': ('en-AU-WilliamNeural', '+4%', '+0Hz'), 'ANALYST': ('en-US-AriaNeural', '+4%', '+0Hz')}
NAR_CANDIDATES = [('en-GB-RyanNeural', '+4%', '+0Hz'), ('en-US-AndrewNeural', '+4%', '+0Hz'), ('en-US-ChristopherNeural', '+4%', '+0Hz')]
YEL_ = rgb('#f4d35e'); WH = (1, 1, 1)

BEATS = []


def B(i, spk, text_, scene, tts=None, **kw): BEATS.append((i, spk, text_, tts, scene, kw))
def CARD(i, title): BEATS.append((i, 'CARD', title, None, None, {}))
def PUNCH(i, rows, spoken=None, tts=None):
    B(i, 'NAR', ' '.join(r[0] for r in rows) if spoken is None else spoken, 'typed', tts, rows=rows, gap=0.3, fx=[(0.0, 'thud', 0.5)])


R = lambda: [(1.0, 'rimshot', 0.45)]

# ====================================================================== HOOK
B('h1', 'NAR', "This is Radiant World.", 'ship', mode='hero', gap=0.05, fx=[(0.0, 'horn', 0.5)])
PUNCH('h2', [("It reported $9.6 billion in revenue.", WH), ("Then told a court it had $10,000 in cash.", YEL_)],
      tts="It reported nine point six billion dollars in revenue. Then told a court it had ten thousand dollars in cash.")
B('h3', 'NAR', "It shipped iron ore across the world, about eighty million tonnes a year.", 'ship', mode='grow', fx=[(0.3, 'horn', 0.4)])
B('h4', 'NAR', "Banks lent it money against invoices. Paper promises that buyers would pay.", 'flow', mode='cash', fx=[(0.3, 'rustle', 0.5), (0.7, 'cash', 0.5)])
B('h5', 'NAR', "Then the buyers were asked about those invoices.", 'phone_check', mode='calls', fx=[(0.2, 'ring', 0.4)])
B('h6', 'NAR', "Lenders say many of them had no record of the trades.", 'cargoes', mode='none', fx=[(0.4, 'buzz', 0.5), (0.6, 'buzz', 0.5)])
B('h7', 'NAR', "Six lenders are now owed about eight hundred and seventy million dollars.", 'lenders', fx=[(0.3, 'cash', 0.5), (0.8, 'thud', 0.7)], shake=(0.8, 14))
B('h8', 'NAR', "The police raided its office. A court took control away from its founder.", 'raid', fx=[(0.2, 'whistle', 0.4)])
B('h9', 'NAR', "Radiant World denies any wrongdoing.", 'ship', mode='paper', label='ALLEGATIONS: DENIED', fx=[(0.4, 'rustle', 0.6)])
PUNCH('h10', [("A billion-dollar fleet.", WH), ("Floating on paper.", YEL_)])
B('h11', 'BANKER_A', "We lent them a hundred million.", 'bank_desk')
B('h12', 'BANKER_B', "Against what?", 'bank_desk')
B('h13', 'BANKER_A', "Five invoices.", 'bank_desk')
B('h14', 'BANKER_B', "Did anyone call the buyer?", 'bank_desk')
B('h15', 'BANKER_A', "Someone did. Eventually.", 'bank_desk', fx=R())
B('h16', 'NAR', "So how do you borrow on cargoes that, according to the buyer, never existed? And who's left holding the paper?", 'ship', mode='sink', fx=[(0.4, 'slide', 0.5)])

# ====================================================================== CH1
CARD('ch1', 'THE INVOICE')
B('a1', 'NAR', "Radiant World was founded in 2003 by Pinkesh Nahar, and based in Singapore.", 'ship', "Radiant World was founded in two thousand three by Pinkesh Nahar, and based in Singapore.",
  mode='hero', label='FOUNDED 2003 - SINGAPORE')
B('a2', 'NAR', "Outside the industry almost nobody knew it. Inside, it became one of the world's biggest iron ore traders.", 'ship', mode='grow')
B('a3', 'NAR', "Its trading volume grew almost ten times in a decade.", 'ship', mode='grow', fx=[(0.5, 'sweep', 0.5)])
B('a4', 'NAR', "For the year to September 2025, it reported nine point six billion dollars in revenue, and a hundred and forty million in profit.", 'cheque', amount='$9.6 BILLION',
  title='REVENUE, FY 2025 (PROFIT: $140.9M)', payee='RADIANT WORLD', fx=[(0.3, 'cash', 0.6)])
B('a5', 'NAR', "Here's how a trader like that gets cash. It ships ore today, and the buyer pays later. Often in ninety days.", 'flow', mode='sell', fx=[(0.3, 'horn', 0.4)])
B('a6', 'NAR', "Ninety days is a long wait. So the trader sells that invoice to a bank, and gets most of the money right now.", 'flow', mode='cash', fx=[(0.4, 'cash', 0.6)])
B('a7', 'NAR', "On day ninety, the buyer pays the bank.", 'flow', mode='pay', fx=[(0.5, 'ding', 0.5)])
B('a8', 'NAR', "A simple example: a ten million dollar invoice. The bank pays nine point eight million today, and keeps the two hundred thousand difference.", 'calc',
  fx=[(0.3, 'chalk', 0.4), (0.6, 'chalk', 0.4)])
B('a9', 'NAR', "That's roughly eight percent a year. Safe, boring money. If the invoice is real.", 'calc', fx=[(0.8, 'thud', 0.5)])
B('a10', 'NAR', "Some deals were what bankers call silent. The buyer isn't told the bank owns the invoice.", 'flow', mode='silent', fx=[(0.4, 'whoosh', 0.4)])
B('a11', 'NAR', "Which means the bank often never talks to the buyer at all. The paper is the proof.", 'flow', mode='trust')
B('a12', 'CUSTOMER', "I'd like to borrow against this IOU.", 'pawn')
B('a13', 'PAWNBROKER', "Who wrote it?", 'pawn')
B('a14', 'CUSTOMER', "A very big company.", 'pawn')
B('a15', 'PAWNBROKER', "Can I call them?", 'pawn')
B('a16', 'CUSTOMER', "Please don't. It's a silent IOU.", 'pawn', fx=R())
PUNCH('a17', [("The whole system", WH), ("runs on trusting paper.", YEL_)])

# ====================================================================== CH2
CARD('ch2', 'MAY 7')
B('b1', 'NAR', "The first crack showed up in April.", 'calendar_scene', month='APR', day='?', year='2026', flips=2, label='INTESA SANPAOLO')
B('b2', 'NAR', "Radiant told Italian bank Intesa Sanpaolo that one buyer was struggling to pay some invoices, and that Radiant would pay them itself.", 'bank_balance',
  mode='promise')
B('b3', 'NAR', "Intesa did something simple. It called every buyer on its Radiant invoices.", 'phone_check', mode='calls', fx=[(0.2, 'ring', 0.4), (0.5, 'ring', 0.4)])
B('b4', 'NAR', "According to a Singapore court ruling, the answer was substantially unanimous. The buyers had no record of the invoices.", 'phone_check', mode='answers',
  fx=[(0.4, 'buzz', 0.4), (0.6, 'buzz', 0.4), (0.8, 'buzz', 0.4)])
B('b5', 'NAR', "On May seventh, Intesa filed a report with the Singapore police.", 'filing', title='POLICE REPORT, MAY 7, 2026', lines_=('filed by: Intesa Sanpaolo', 'subject: Radiant invoices', 'described as: "fictitious"'),
  hl=2, note='REPORTED', col='#ff8a7a', fx=[(0.5, 'thud', 0.6)])
B('b6', 'NAR', "Nothing became public. And about a month later, in June, Mizuho Bank lent Radiant nearly a hundred million dollars.", 'two_dates', fx=[(0.6, 'cash', 0.5)])
B('b7', 'NAR', "That loan was backed by invoices for five iron ore cargoes, apparently sold to Glencore, one of the world's biggest commodity traders.", 'cargoes', mode='five',
  fx=[(0.3, 'pop', 0.4), (0.5, 'pop', 0.4), (0.7, 'pop', 0.4)])
B('b8', 'NAR', "On August eleventh, Glencore told Mizuho those five trades and their invoices did not exist.", 'cargoes', mode='none', fx=[(0.5, 'thud', 0.9)], shake=(0.5, 20))
B('b9', 'NAR', "Mizuho says Radiant then forwarded an email, supposedly from a Glencore executive, promising payment.", 'email')
B('b10', 'NAR', "Glencore says that email was generated fraudulently. Radiant denies wrongdoing, and calls this a commercial dispute with Glencore.", 'email', fx=[(0.4, 'buzz', 0.5)])
B('b11', 'NAR', "Which brings up the first fight.", 'debate', q='WHO IS MORE TO BLAME?', a_='WHOEVER MADE THE PAPER', b_='BANKS THAT NEVER CALLED')
B('b12', 'NAR', "One bank picked up the phone and found the problem in days. Others lent for months. Should a bank lend millions without one phone call?", 'debate',
  q='WHO IS MORE TO BLAME?', a_='WHOEVER MADE THE PAPER', b_='BANKS THAT NEVER CALLED', fx=[(0.6, 'buzz', 0.4)])
PUNCH('b13', [("The cheapest fraud check", WH), ("is a phone call.", YEL_)])

# ====================================================================== CH3
CARD('ch3', 'THE EXITS')
B('c1', 'NAR', "July thirty-first. Bloomberg reported that Vitol, Cargill and Glencore had stopped doing business with Radiant World.", 'exits',
  "July thirty-first. Bloomberg reported that Vitol, Cargill and Glencore had stopped doing business with Radiant World.", fx=[(0.3, 'thud', 0.4), (0.5, 'thud', 0.4), (0.7, 'thud', 0.4)])
B('c2', 'NAR', "The same day, Radiant called the claims inaccurate and unsubstantiated, and said it was operating normally.", 'quote_card',
  lines_=('"inaccurate and unsubstantiated"',), who='RADIANT WORLD STATEMENT, JULY 31, 2026')
B('c3', 'NAR', "Later, Vitol told Deutsche Bank that contracts with Radiant, supposedly signed by Vitol's own finance chief, were fake.", 'news',
  head=('VITOL: CONTRACTS WITH', 'OUR CFO\'S SIGNATURE FAKE'), sub='BLOOMBERG, SEPT 2026', fx=[(0.3, 'rustle', 0.6)])
B('c4', 'NAR', "On August twentieth, Singapore police confirmed they were looking into the company.", 'calendar_scene', month='AUG', day='20', year='2026', flips=2)
B('c5', 'NAR', "Days later, officers raided its Singapore office and questioned staff. No charges had been announced.", 'raid', fx=[(0.2, 'whistle', 0.4)])
B('c6', 'TRADER_A', "Radiant called. They want to sell us ore.", 'trading', tick_text='IRON ORE   RADIANT?   VITOL   CARGILL')
B('c7', 'TRADER_B', "With an invoice?", 'trading', tick_text='IRON ORE   RADIANT?   VITOL   CARGILL')
B('c8', 'TRADER_A', "Of course.", 'trading', tick_text='IRON ORE   RADIANT?   VITOL   CARGILL')
B('c9', 'TRADER_B', "Then we'll be calling the buyer first.", 'trading', tick_text='IRON ORE   RADIANT?   VITOL   CARGILL', fx=R())
B('c10', 'NAR', "The lawsuits arrived fast. Mizuho sued, and asked a court to put Radiant under outside management.", 'news', head=('MIZUHO SUES', 'RADIANT WORLD'), sub='SINGAPORE HIGH COURT, AUG 28')
B('c11', 'NAR', "Trade finance platform Incomlend sued Radiant and its founder for over thirty-four million dollars.", 'news', head=('INCOMLEND CLAIM:', '$34M+'), sub='FILED AUG 24, 2026')
B('c12', 'NAR', "And a fund run by a Jefferies unit sued in London, alleging a fraudulent scheme worth half a billion dollars.", 'news', head=('JEFFERIES-RUN FUND:', '$500M CLAIM'),
  sub='LONDON HIGH COURT')
PUNCH('c13', [("Three of the biggest traders left.", WH), ("Then the lawyers arrived.", YEL_)])

# ====================================================================== CH4
CARD('ch4', '$10,000')
B('d1', 'NAR', "The London court froze up to four hundred and ninety-nine million dollars of assets linked to Radiant.", 'freeze', fx=[(0.3, 'freeze', 0.7)])
B('d2', 'NAR', "Its founder was limited to four thousand pounds a week in living expenses.", 'freeze')
B('d3', 'NAR', "Then came the strangest number of all. In a court statement, Radiant said it had about ten thousand dollars in cash.", 'bank_balance', mode='drop',
  fx=[(0.3, 'slide', 0.6), (0.8, 'thud', 0.8)], shake=(0.8, 16))
B('d4', 'NAR', "A year earlier, it had reported around two hundred million.", 'bank_balance', mode='drop')
B('d5', 'NAR', "Picture someone earning ninety-six thousand dollars a year, with ten cents in the bank. Same ratio.", 'bank_balance', mode='ratio', fx=[(0.6, 'plink', 0.5)])
B('d6', 'NAR', "Radiant's own court filing listed what six lenders were still owed.", 'lenders')
B('d7', 'NAR', "The Jefferies-run fund, about three hundred and fifty-three million dollars. Intesa, two hundred and thirty-eight million.", 'lenders', fx=[(0.3, 'cash', 0.4), (0.6, 'cash', 0.4)])
B('d8', 'NAR', "Deutsche Bank, about a hundred and three million. Mizuho, ninety-seven million. Two smaller lenders, about seventy-nine million together.", 'lenders',
  fx=[(0.3, 'cash', 0.4), (0.6, 'cash', 0.4)])
B('d9', 'NAR', "Total: about eight hundred and seventy million dollars.", 'lenders', fx=[(0.4, 'thud', 0.8)], shake=(0.42, 14))
B('d10', 'NAR', "Interestingly, lenders on Radiant's ordinary trade loans had been repaid. The money still owed is to the lenders who bought its invoices.", 'flow', mode='trust')
B('d11', 'SAVER', "Ten thousand dollars?", 'living')
B('d12', 'ANALYST', "Ten thousand.", 'living')
B('d13', 'SAVER', "I have more than that.", 'living')
B('d14', 'ANALYST', "You also didn't report nine point six billion in revenue.", 'living', fx=R())
B('d15', 'NAR', "Second fight. Japanese bank Mizuho quietly paused this kind of silent invoice financing across Asia for two months.", 'pause_sign', fx=[(0.5, 'thud', 0.6)])
B('d16', 'NAR', "Some say that's sensible. Others say banks will just restart once the headlines fade.", 'debate', q='WILL BANKS LEARN?',
  a_='YES - THEY GOT BURNED', b_='NO - THEY FORGET FAST')
PUNCH('d17', [("$9.6 billion in sales.", WH), ("$10,000 in the bank.", YEL_)],
      tts="Nine point six billion dollars in sales. Ten thousand dollars in the bank.")

# ====================================================================== CH5
CARD('ch5', 'THE JUDGE')
B('e1', 'NAR', "September twenty-fourth. A Singapore High Court judge made the biggest move yet.", 'calendar_scene', month='SEP', day='24', year='2026', flips=2)
B('e2', 'NAR', "She placed Radiant's main company under interim judicial management, run by three managers from KPMG.", 'news', head=('KPMG TAKES CONTROL', 'OF RADIANT WORLD'),
  sub='FOUNDER REMOVED FROM CONTROL')
B('e3', 'NAR', "Radiant had argued it wasn't insolvent, and didn't need outside managers. The court disagreed.", 'news', head=('RADIANT: "NOT INSOLVENT"', 'COURT: MANAGERS NEEDED'),
  sub='SEPT 24, 2026')
B('e4', 'NAR', "The judge wrote that the managers would find out how endemic any fraud is.", 'quote_card', lines_=('"to ascertain how endemic', 'any fraud is"'),
  who='JUSTICE KRISTY TAN, SINGAPORE HIGH COURT')
B('e5', 'NAR', "Radiant said it was owed more than a billion dollars by customers. The judge gave that little weight.", 'owed_loop')
B('e6', 'NAR', "Over two hundred and ten million of it was owed by companies she noted were related to Radiant itself.", 'owed_loop', fx=[(0.6, 'buzz', 0.5)])
B('e7', 'NAR', "Radiant fights back. It sued Glencore for about two billion dollars.", 'tug', fx=[(0.4, 'thud', 0.5)])
B('e8', 'NAR', "Glencore calls that claim meritless, and the judge called its outcome pure speculation.", 'tug')
B('e9', 'NAR', "Third fight. Radiant says this is a business dispute with a giant that wants it gone. The lenders say the paper was fake.", 'debate', q='WHO DO YOU BELIEVE?',
  a_='RADIANT: "A DISPUTE"', b_='LENDERS: "FAKE PAPER"')
B('e10', 'NAR', "Courts haven't ruled on fraud. No one has been convicted of anything.", 'debate', q='WHO DO YOU BELIEVE?', a_='RADIANT: "A DISPUTE"', b_='LENDERS: "FAKE PAPER"')
B('e11', 'NAR', "Meanwhile the case keeps spreading. A US fund filed a criminal complaint in Switzerland in October.", 'world_map', fx=[(0.2, 'pop', 0.4), (0.4, 'pop', 0.4), (0.6, 'pop', 0.4), (0.8, 'pop', 0.4)])
PUNCH('e12', [("A billion owed to it.", WH), ("A judge who isn't convinced.", YEL_)])

# ====================================================================== CH5b
CARD('ch5b', 'WHO PAYS?')
B('w1', 'NAR', "So who actually loses the money? Start with the banks.", 'lenders')
B('w2', 'NAR', "Intesa says its exposure is around two hundred million euros, and it has set money aside for losses.", 'cheque', amount='~EUR 200 MILLION', title='INTESA EXPOSURE (PROVISION TAKEN)',
  payee='?', fx=[(0.3, 'thud', 0.5)])
B('w3', 'NAR', "Deutsche Bank says its claim of about a hundred and three million dollars is its maximum exposure, and it's pursuing every way to get it back.", 'cheque', amount='$102.59M',
  title='DEUTSCHE BANK: "MAXIMUM EXPOSURE"', payee='?')
B('w4', 'NAR', "The Jefferies-run fund behind the biggest claim is reportedly being wound down, after big bets on both Radiant and a collapsed US auto parts company.", 'news',
  head=('JEFFERIES-RUN FUND', 'REPORTED WIND-DOWN'), sub='AFTER RADIANT + FIRST BRANDS BETS')
B('w5', 'NAR', "Big insurers Allianz and Zurich say they have no material exposure.", 'news', head=('ALLIANZ, ZURICH:', '"NO MATERIAL EXPOSURE"'), sub='SEPT 2026')
B('w6', 'NAR', "And inside Radiant, more jobs were cut after the founder lost control.", 'job_cuts')
B('w7', 'BANKER_A', "So who pays for the fake paper?", 'bank_desk')
B('w8', 'BANKER_B', "Allegedly fake.", 'bank_desk')
B('w9', 'BANKER_A', "Fine. Who pays for the allegedly fake paper?", 'bank_desk')
B('w10', 'BANKER_B', "Whoever bought it last.", 'bank_desk', fx=R())
PUNCH('w11', [("Paper changes hands fast.", WH), ("Losses stay where they land.", YEL_)])

# ====================================================================== CH6
CARD('ch6', 'PAPER SHIPS')
B('f1', 'NAR', "So how did a nine billion dollar trader end up here?", 'ship', mode='paper')
B('f2', 'NAR', "If the lenders are right, it's the oldest trick in finance. Borrow against sales that never happened.", 'ship', mode='paper', label='ALLEGED, NOT PROVEN')
B('f3', 'NAR', "If Radiant is right, it's a war with a much bigger rival, and the banks panicked.", 'tug')
B('f4', 'NAR', "Either way, the system's weak spot is clear. Trade finance runs on documents. Invoices, contracts, emails.", 'flow', mode='trust')
B('f5', 'NAR', "And one bank found the problem by doing the most old-fashioned thing possible. It asked.", 'phone_check', mode='answers')
B('f6', 'NAR', "Now KPMG has the books, the police have the files, and six lenders are waiting to learn how much is real.", 'ship', mode='sink', label='$870M: HOW MUCH IS REAL?')
PUNCH('f7', [("Iron ore is heavy.", WH), ("Paper floats. Until it doesn't.", YEL_)])

# ====================================================================== build
L = [(i, spk, t, tts, kw.get('gap', 0.3 if spk == 'CARD' else (0.12 if spk == 'NAR' else 0.08))) for i, spk, t, tts, sc, kw in BEATS]
SH = Show(HERE, L, VOICES, 'radiant_world_paper.mp4', card_len=1.4, part_label='MINDSCOPE')
T = SH.T
talk = lambda s: SH.talk(s, E.TNOW)
LEFT = ('TRADER_A', 'BANKER_A', 'CUSTOMER', 'SAVER')
SCN = {
    'trading': lambda c, k, tg, **kw: trading(c, k, tg, talk=talk, tick_text=kw.pop('tick_text', 'IRON ORE   SGX   LME'), **kw),
    'living': lambda c, k, tg, **kw: living(c, k, tg, talk=talk),
    'bank_desk': lambda c, k, tg, **kw: bank_desk(c, k, tg, talk=talk),
    'pawn': lambda c, k, tg, **kw: pawn(c, k, tg, talk=talk),
}
SKIT_CAM = {'bank_desk': {'L': (760, 620, 1.3), 'R': (1160, 620, 1.3)}, 'pawn': {'L': (660, 620, 1.3), 'R': (1260, 620, 1.3)},
            'living': {'L': (680, 600, 1.35), 'R': (1240, 600, 1.35)}, 'trading': {'L': (680, 600, 1.35), 'R': (1240, 600, 1.35)}}
AMB = {'trading': 'office', 'living': 'living', 'bank_desk': 'office', 'pawn': 'shop', 'ship': 'none', 'cargoes': 'none', 'raid': 'none',
       'phone_check': 'office', 'pause_sign': 'office', 'email': 'office', 'tug': 'none', 'debate': None, 'typed': None}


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
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='mystery', seed=1266, bpm=84), audition_args=('NAR', NAR_CANDIDATES))
