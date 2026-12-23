"""
THE SCRIPT.  TITLE: How a War in Iran Made a Nigerian Refinery Rich   (MindScope, about 23 minutes, most of it inside 3D worlds)
Fingerprint 722058469: entry = a place at a precise time (a Lagos refinery gate, 2 March 2026); lens = the money;
structure = two timelines that meet (the Gulf and Lekki); comparison worlds = a Lagos market, a generator seller in a blackout,
a football club's wage bill, a roadside tea stand; cast = tired night-shift people; ending = the last number, then a quiet line.

S(scene, lines, w=[event words], **options). Each line is "WHO text".
N@C0-01 = DEV_O's own recording of line C0-01 (voice/C0-01.flac). Other letters are AI skit voices (see VOICES in video.py).
A line ending in ~ gets a longer breath, ^ a long hold. w = words that trigger the drawings, in order.
Scenes named w_<world> happen inside the three.js worlds (web/worlds_a.js, worlds_b.js); cast = [[anchor, look, voice], ...].
AI skit voices: T Tank, L Lola the analyst, E Emeka the engineer, B Mama T, J and O young and old workers, W Sule the driver, Y the kid, Z a reporter.
Skits only restate what the narrator says. Facts as of 21 December 2026. Sources are in README.txt.
"""
SHOTS = []
def S(scene, lines, w=(), **kw):
    SHOTS.append(dict(scene=scene, lines=[l.strip() for l in lines.strip().split('\n')], w=list(w), kw=kw))
def CH(title): S('chapter', '', title=title)


S('w_street', """N@C0-01 Lagos. The second of March, twenty twenty-six. Just after midnight.""", ['Lagos', 'midnight'], p=[774], night=1, label='LAGOS, 2 MARCH 2026, 00:05', mode='station')
S('w_street', """N@C0-02 A tanker driver is waiting at the biggest refinery in Africa.""", ['tanker', 'biggest'], mode='wait', tr='snap')
S('w_street', """N@C0-03 The gate does not open.""", ['not'], mode='shut')
S('w_street', """N@C0-04 Loading has stopped.""", ['stopped'], mode='sign', tr='snap')
S('w_table', """N@C0-05 Two days earlier, bombs fell on Iran.""", ['bombs', 'Iran'], mode='strike', tr='whip', stamp='TWO DAYS EARLIER', stamp2='THE GULF')
S('w_table', """N@C0-06 And a narrow strip of sea in the Gulf went quiet.~""", ['narrow', 'quiet'], mode='freeze')
S('w_street', """N@C0-07 Within three weeks, Nigerians would pay about two-thirds more for petrol.""", ['three', 'two-thirds'], p=[774, 1275], ro=1, night=1, tr='push', mode='station')
S('w_street', """N@C0-08 And the refinery behind that dark gate?""", ['refinery'], mode='wake', cam='yard', night=1, tr='snap')
S('w_street', """N@C0-09 It made four point seven three billion dollars in nine months.""", ['four', 'nine'], mode='cashrain', cam='yard', night=1)
S('w_street', """N@C0-10 A year earlier, it was losing money.""", ['losing'], mode='plaster', cam='yard', night=1)
S('card', """N@C0-11 One war. Two very different bills.~""", punch=2)
S('w_street', """A Oga, the price has changed again.
D Since this morning?
A Since I started talking.~""", mode='skit', p=[774], tr='snap')
S('titlecard', """N@C0-15 So how does a war in Iran make a Nigerian refinery rich?""", ['war', 'rich'], tr='iris')
S('drip', """N@C0-16 And who even paid for it?~""", ['paid'])

CH('Selling Tomatoes, Buying Stew')
S('w_delta', """N@C1-01 To understand the money, start with a strange old habit.""", ['money', 'habit'], mode='wide', stamp=['NIGER DELTA'])
S('w_delta', """N@C1-02 For decades, Nigeria pumped crude oil out of the ground.""", ['decades', 'ground'], mode='pumps', tr='snap')
S('w_delta', """N@C1-03 Then it shipped that crude oil abroad.""", ['abroad'], mode='export', corner=['CRUDE OUT', 0], tr='push')
S('w_delta', """J Where does all this crude go?
O On a ship. Far away.
J And it comes back?
O As petrol. With a bigger price tag.~""", mode='workers', cast=[['w1', 'jj', 'J'], ['w2', 'oo', 'O']], tr='snap')
S('w_site', """N@C1-04 Refineries in other countries turned it into petrol.""", ['Refineries', 'petrol'], cam='columns', mode='done', dusk=1, stamp=['SOMEWHERE ABROAD'], tr='whip')
S('w_dock', """N@C1-05 And Nigeria bought the petrol back.""", ['back'], mode='ship', corner=['PETROL IN', 0], tr='whip')
S('w_dock', """J Another ship of petrol from abroad.
O Made from our own crude?
J Shipped out, cooked, shipped back.
O So we pay for the round trip.~""", mode='duo', cast=[['d1', 'jj', 'J'], ['d2', 'oo', 'O']], tr='snap')
S('w_market', """N@C1-06 Picture a woman selling her tomatoes at Mile 12 market in the morning.""", ['tomatoes', 'morning'], mode='aisle', stamp=['MILE 12 MARKET', 'LAGOS'], tr='push')
S('w_market', """N@C1-07 Then buying them back as stew in the evening, at a much higher price.""", ['stew', 'higher'], mode='mama', cast=[['mama', 'mamat', None, {'base': 'hold'}]], corner=['MUCH HIGHER', 1])
S('w_market', """N@C1-08 That was the deal.~""", ['deal'], mode='buka', cast=[['mama', 'mamat'], ['buyer', 'cust']], tr='snap')
S('w_market', """R Mama T, how much is the stew today?
B Double what you paid for the tomatoes this morning.""", mode='buyer', cast=[['mama', 'mamat', 'B'], ['buyer', 'cust', 'R']], tr='snap')
S('w_market', """R But I sold you those tomatoes!
B And I cooked them. Cooking costs money.~""", mode='mama', cast=[['mama', 'mamat', 'B', {'base': 'hips'}], ['buyer', 'cust', 'R']], tr='snap')
S('w_office', """N@C1-09 The year before Dangote's refinery opened, Nigeria imported nearly four hundred thousand barrels of fuel a day.""", ['imported', 'four'], mode='wall', board={'wall': {'type': 'num', 'title': 'FUEL IMPORTS, BARRELS A DAY', 'a': 0, 'b': 395000, 'ev': 1, 'sub': 'THE YEAR BEFORE THE REFINERY'}}, tr='push')
S('w_delta', """N@C1-10 The country did have its own refineries.""", ['own'], mode='oldref', stamp=["NIGERIA'S OWN REFINERIES"], tr='snap')
S('w_delta', """N@C1-11 About four of them.""", ['four'], mode='oldref', corner=['4 REFINERIES', 0])
S('w_delta', """N@C1-12 Governments reportedly spent around eighteen billion dollars on them.""", ['spent', 'eighteen'], mode='old2', corner=['$18 BILLION', 1, 'REPORTEDLY SPENT'])
S('w_delta', """N@C1-13 They barely ran.""", ['barely'], mode='oldref', dusk=1, corner=['BARELY RAN', 0])
S('w_delta', """G Is it working today?
H It is resting.
G Since when?
H Since before I was hired.~""", mode='old2', cast=[['old1', 'g1', 'G'], ['old2', 'g2', 'H']], tr='snap')
S('w_delta', """J Papa, you worked here?
O Thirty years.
J How many of them was it running?
O Ask me an easier question.~""", mode='old2', cast=[['old1', 'jj', 'J'], ['old2', 'oo', 'O']], tr='snap')
S('build', """N@C1-18 In September twenty thirteen, Aliko Dangote announced his own refinery.""", ['September', 'announced'], mode='blueprint', tr='push')
S('w_site', """N@C1-19 Not a small one.""", ['small'], mode='build', cam='aerial', corner=['NOT A SMALL ONE', 0])
S('w_site', """N@C1-20 He chose Lekki, on the eastern edge of Lagos.""", ['Lekki', 'edge'], mode='build', cam='aerial', stamp=['LEKKI', 'EASTERN EDGE OF LAGOS'], tr='whip')
S('w_site', """J Oga Emeka, this place is just sand.
E Today. One day, it will be the biggest refinery in Africa.
J One day when?
E You have somewhere else to be?~""", mode='build', cam='workers', cast=[['w1', 'jj', 'J'], ['w2', 'emeka', 'E']], tr='snap')
S('w_office', """N@C1-21 The build took about ten years.""", ['build', 'ten'], mode='wall', board={'wall': {'type': 'cal', 'top': 'YEAR', 'a': '2013', 'b': '2023', 'ev': 1}}, tr='snap')
S('w_site', """N@C1-22 One distillation column alone weighs about two thousand three hundred and fifty tonnes.""", ['column', 'two'], mode='build', cam='build', corner=['2,350 TONNES', 1, 'ONE COLUMN'], tr='push')
S('w_site', """N@C1-23 It stands one hundred and twelve metres tall.""", ['one', 'tall'], mode='done', cam='columns', corner=['112 METRES', 0])
S('w_site', """L Emeka, what does a column like that actually do?
E It cooks crude oil, and sorts it.""", mode='done', cam='duo', cast=[['emeka', 'emeka', 'E'], ['lola', 'lola', 'L']], tr='snap')
S('w_site', """E Heat the crude. The lightest part rises to the top, as gas.
E Petrol and jet fuel collect in the middle.
E Diesel sits lower. The heavy oil stays at the bottom.""", ['gas', 'Petrol', 'jet', 'Diesel', 'heavy'], mode='column', cam='column', tr='snap')
S('w_site', """L So one barrel becomes many products.
E And each one sells at its own price.~""", mode='done', cam='duo', cast=[['emeka', 'emeka', 'E'], ['lola', 'lola', 'L']], tr='snap')
S('build', """N@C1-24 Another part weighed three thousand tonnes, and it travelled by road.""", ['three', 'road'], mode='trailer', tr='whip')
S('build', """N@C1-25 In May twenty twenty-three, the ribbon was cut.""", ['May', 'ribbon'], mode='ribbon', tr='snap')
S('w_site', """J It is finished!
E It is built. Finished is when it runs.~""", mode='done', cam='duo', cast=[['emeka', 'jj', 'J'], ['lola', 'emeka', 'E']], tr='snap')
S('w_site', """N@C1-26 The price tag was around twenty billion dollars.""", ['price', 'twenty'], mode='done', cam='tank', cast=[['tank', 'TANK', None, {}]], corner=['$20 BILLION', 1, 'THE PRICE TAG'])
S('w_site', """N@C1-27 Capacity: six hundred and fifty thousand barrels a day.""", ['Capacity', 'six'], mode='done', cam='wide', corner=['650,000', 1, 'BARRELS A DAY'])
S('w_site', """T Six hundred and fifty thousand barrels a day.
E Every day?
T Every single day. I don't take weekends.~""", mode='done', cam='tank', cast=[['tank', 'TANK', 'T', {'smile': 0.6}], ['tp', 'emeka', 'E']], tr='snap')
S('hero', """N@C1-28 On paper, that is enough for all of Nigeria's petrol, with some left to sell.""", ['enough', 'sell'], mode='split')
S('hero', """N@C1-29 The plan was simple. Nigerian crude in. Nigerian fuel out.""", ['simple', 'crude', 'fuel'], mode='plan')
S('w_site', """E Crude in, fuel out. Ready?
T Ready. Where is the crude?
E Coming.
T From where?
E ...Coming.~""", mode='done', cam='tank', cast=[['tank', 'TANK', 'T', {}], ['tp', 'emeka', 'E']], tr='snap')
S('card', """N@C1-30 Then the plan met Nigeria.~""", punch=3)

CH('A Giant With No Food')
S('w_site', """N@C2-01 Production started in January twenty twenty-four.""", ['Production', 'January'], mode='done', cam='wide', dusk=1, stamp=['LEKKI', 'JANUARY 2024'])
S('w_site', """J Lights on!
E Crude flowing!
J So what now?
E Now we feed it. Every single day.~""", mode='done', cam='yard', dusk=1, cast=[['yard', 'jj', 'J'], ['yard2', 'emeka', 'E']], tr='snap')
S('w_site', """N@C2-02 And the giant was hungry, really hungry.""", ['hungry', 'really'], mode='done', cam='tank', cast=[['tank', 'TANK', None, {'smile': -0.5, 'brow': -0.6}]], tr='snap')
S('hero', """N@C2-03 A refinery eats crude oil. Lots of it.""", ['eats', 'Lots'], mode='bowl')
S('w_site', """T I am hungry.
E You ate yesterday.
T I eat every day. Hundreds of thousands of barrels.
E Oya, let me make some calls.~""", mode='done', cam='tank', cast=[['tank', 'TANK', 'T', {'smile': -0.4}], ['tp', 'emeka', 'E']], tr='snap')
S('w_delta', """N@C2-04 Nigeria is an oil producing country, so feeding it should have been easy.""", ['oil', 'easy'], mode='pumps', tr='push')
S('oil', """N@C2-05 It was not, actually.""", ['not'], mode='closed')
S('hero', """N@C2-06 Local crude was hard to get.""", ['Local', 'hard'], mode='door', tr='whip')
S('w_dock', """N@C2-07 So the refinery shipped crude in from the United States and Brazil.""", ['United', 'Brazil'], mode='ship', stamp=['CRUDE FROM', 'THE US AND BRAZIL'], tr='push')
S('hero', """N@C2-08 Paid for in dollars.""", ['dollars'], mode='dollars', tr='snap')
S('w_office', """L Crude from America. Paid in dollars.
E And we sell our fuel in naira.
L So when the naira falls...
E ...our crude gets more expensive. I know, I know.~""", mode='duo', cast=[['s1', 'lola', 'L'], ['s2', 'emeka', 'E']], tr='snap')
S('w_market', """N@C2-09 Like running a buka in Surulere and importing rice from Texas.""", ['buka', 'Texas'], mode='buka', cast=[['mama', 'mamat'], ['buyer', 'cust']], stamp=['SURULERE', 'LAGOS'], tr='whip')
S('ring', """N@C2-10 Then came the fights.""", ['fights'], mode='bell', tr='snap')
S('ring', """N@C2-11 Fuel importers did not love a giant next door.""", ['importers', 'giant'], mode='importers', tr='push')
S('w_hall', """N@C2-12 The regulator and the refinery argued in public.""", ['regulator', 'argued'], mode='wide', stamp=['IN PUBLIC'], tr='snap')
S('w_hall', """N@C2-13 Dangote accused the regulator of undermining the market instead of protecting it.""", ['accused', 'undermining'], mode='podium', cast=[['podium', 'dang', None, {'base': 'point'}]])
S('ring', """N@C2-14 Lawmakers stepped in to cool things down.""", ['Lawmakers', 'cool'], mode='referee')
S('w_hall', """Z Is the fight over?
J Until the next press conference.~""", mode='reporters', cast=[['r1', 'zara', 'Z'], ['r2', 'jj', 'J']], tr='snap')
S('w_office', """N@C2-15 The government told NNPC to sell crude to the refinery in naira, not in dollars. What?""", ['NNPC', 'naira'], mode='wall', board={'wall': {'type': 'text', 'title': 'CRUDE FOR THE REFINERY', 'lines': ['SOLD IN NAIRA', 'NOT IN DOLLARS'], 'evs': [0, 1], 'hi': 1}}, tr='push')
S('w_office', """E Crude in naira?
L That is what the government said.
E So we stop worrying about dollars?
L We worry a little less.~""", mode='duo', cast=[['s1', 'lola', 'L'], ['s2', 'emeka', 'E']], tr='snap')
S('w_street', """N@C2-16 A price war followed.""", ['price'], mode='boards', day=1, dry=1, billboards=1, board={'bb0': {'type': 'text', 'title': 'PRICE', 'lines': ['WAR'], 'size': 0.3}, 'bb1': {'type': 'text', 'title': 'PRICE', 'lines': ['WAR'], 'size': 0.3}, 'bb2': {'type': 'text', 'title': 'PRICE', 'lines': ['WAR'], 'size': 0.3}}, tr='whip')
S('w_street', """N@C2-17 Dangote petrol went on sale at seven hundred and thirty-nine naira a litre at MRS stations.""", ['seven', 'MRS'], mode='boards', day=1, dry=1, billboards=1, board={'bb0': {'type': 'num', 'title': 'MRS: DANGOTE PETROL', 'a': 739, 'b': 739, 'pre': 'N', 'sub': 'A LITRE'}, 'bb1': {'type': 'text', 'title': 'RIVALS', 'lines': ['...']}, 'bb2': {'type': 'text', 'title': 'NNPC', 'lines': ['...']}})
S('w_street', """N@C2-18 Rivals were charging more than nine hundred.""", ['Rivals', 'nine'], mode='boards', day=1, dry=1, billboards=1, board={'bb0': {'type': 'num', 'title': 'MRS: DANGOTE PETROL', 'a': 739, 'b': 739, 'pre': 'N', 'sub': 'A LITRE'}, 'bb1': {'type': 'num', 'title': 'RIVALS', 'a': 0, 'b': 900, 'pre': 'N', 'suf': '+', 'ev': 1, 'col': '#ff7a6a'}, 'bb2': {'type': 'text', 'title': 'NNPC', 'lines': ['...']}})
S('w_street', """N@C2-19 NNPC cut its prices too.""", ['cut'], mode='boards', day=1, dry=1, billboards=1, board={'bb0': {'type': 'num', 'title': 'MRS: DANGOTE PETROL', 'a': 739, 'b': 739, 'pre': 'N', 'sub': 'A LITRE'}, 'bb1': {'type': 'num', 'title': 'RIVALS', 'a': 900, 'b': 900, 'pre': 'N', 'suf': '+', 'col': '#ff7a6a'}, 'bb2': {'type': 'text', 'title': 'NNPC', 'lines': ['PRICES', 'CUT'], 'evs': [0, 0], 'hi': 1}})
S('w_street', """M Petrol is cheaper today?
F Shh. Don't say it loud. It will hear you.~""", mode='skit2', cam='skit', day=1, dry=1, cast=[['kunle', 'mot1', 'M'], ['att', 'mot2', 'F']], tr='snap')
S('staff', """N@C2-22 Then, in September twenty twenty-five, the refinery dismissed about eight hundred workers.""", ['September', 'eight'], mode='ids', tr='push')
S('staff', """N@C2-23 It accused them of sabotage.""", ['sabotage'], mode='alleged', tr='snap')
S('staff', """N@C2-24 The oil workers' union, PENGASSAN, picketed oil facilities in response.""", ['union', 'picketed'], mode='picket', tr='whip')
S('staff', """N@C2-25 Through all of this, the books looked bad.""", ['books', 'bad'], mode='ledger', tr='push')
S('w_office', """L These numbers are red.
E How red?
L Tomato red.~""", mode='duo', cast=[['s1', 'lola', 'L'], ['s2', 'emeka', 'E']], tr='snap')
S('hero', """N@C2-26 Twenty twenty-five ended with a loss of four hundred and seventy-six million dollars.""", ['loss', 'four'], mode='slap', tr='snap')
S('card', """N@C2-27 Africa's biggest refinery, losing money.~""", punch=3)
S('cal', """N@C2-28 Then, in February twenty twenty-six, things turned.""", ['February', 'turned'], a='JAN', b='FEB', top='2026', tr='snap')
S('w_site', """N@C2-29 After maintenance, capacity went up to seven hundred thousand barrels a day.""", ['maintenance', 'seven'], mode='done', cam='columns', corner=['700,000', 1, 'BARRELS A DAY'])
S('w_site', """T Seven hundred thousand barrels a day!
E After maintenance, you are stronger.
T And calmer. Nothing can go wrong now.
E Please, don't say that.~""", mode='done', cam='tank', cast=[['tank', 'TANK', 'T', {'smile': 0.8}], ['tp', 'emeka', 'E']], tr='snap')
S('w_street', """N@C2-30 Petrol at the gate dropped to seven hundred and seventy-four naira.""", ['dropped', 'seventy-four'], mode='station', day=1, dry=1, p=[799, 774], ro=0, stamp=['FEBRUARY 2026'], tr='push')
S('sunset', """N@C2-31 For a moment, everything looked calm.""", ['calm'], tr='whip')
S('w_street', """D Seven seventy-four? Fill it up.
A Enjoy it, Oga.
D Why?
A I don't know. I just have a feeling.~""", mode='skit2', cam='skit', day=1, dry=1, cast=[['kunle', 'kunle', 'D'], ['att', 'att', 'A']], tr='snap')
S('cal', """N@C2-32 That moment lasted a few weeks.~""", ['few'], a='FEB', b='28', top='FEB', mode='circle')

CH('The Door Shuts')
S('w_table', """N@C3-01 On the twenty-eighth of February, the United States and Israel struck Iran.""", ['February', 'struck'], mode='strike', label='28 FEBRUARY 2026')
S('w_table', """N@C3-02 Iran hit back across the Gulf.""", ['hit', 'Gulf'], mode='hitback', tr='snap')
S('w_table', """N@C3-03 Then it shut the Strait of Hormuz.""", ['shut'], mode='shut')
S('w_table', """J They shut it?
L They shut it.
J Can't the ships just go around?
L Around what? It is the only sea door out of the Gulf.~""", mode='skit', cast=[['a1', 'jj', 'J'], ['a2', 'lola', 'L']], tr='snap')
S('w_table', """N@C3-04 Hormuz is a narrow sea lane between Iran and the Arabian Peninsula.""", ['narrow', 'Arabian'], mode='zoom', tr='snap')
S('w_table', """J Why does one strip of sea matter so much?
L Because a fifth of the world's oil squeezes through it.
J And if it closes?
L Then every tank in the world gets thirsty.~""", mode='skit', cast=[['a1', 'jj', 'J'], ['a2', 'lola', 'L']], tr='snap')
S('w_bridge', """N@C3-05 Picture the Third Mainland Bridge at rush hour.""", ['Bridge', 'rush'], mode='rush', tr='whip', label='THIRD MAINLAND BRIDGE, LAGOS')
S('w_bridge', """N@C3-06 Now picture one fifth of the world's oil crossing it.""", ['fifth', 'crossing'], mode='tankers')
S('w_bridge', """N@C3-07 Before the war, about twenty million barrels a day went through that lane.""", ['war', 'twenty'], mode='counter')
S('w_table', """N@C3-08 In March, crude exports through it fell to almost zero.""", ['March', 'zero'], mode='zero', tr='whip')
S('w_dock', """J No ships from the Gulf this week.
O None?
J Almost none.
O Then somebody, somewhere, is going to call us.~""", mode='duo', cast=[['d1', 'jj', 'J'], ['d2', 'oo', 'O']], tr='snap')
S('w_table', """N@C3-09 Oil prices jumped.""", ['jumped'], mode='board', board={'wall': {'type': 'num', 'title': 'BRENT CRUDE, $ A BARREL', 'a': 70, 'b': 90, 'pre': '$', 'ev': 0}}, tr='snap')
S('w_table', """N@C3-10 On the ninth of March, Brent crude touched almost one hundred and nineteen dollars a barrel.""", ['Brent', 'nineteen'], mode='board', board={'wall': {'type': 'num', 'title': 'BRENT CRUDE, $ A BARREL', 'a': 90, 'b': 119, 'pre': '$', 'ev': 1, 'sub': '9 MARCH 2026'}})
S('w_office', """J One hundred and nineteen dollars!
L Per barrel.
J My heart cannot take this.
L Your car cannot take it either.~""", mode='duo', cast=[['s1', 'jj', 'J'], ['s2', 'lola', 'L']], tr='snap')
S('w_space', """N@C3-11 Europe lost about a quarter of its diesel and jet fuel supply.""", ['Europe', 'quarter'], mode='europe', corner=['1 IN 4', 1, "OF EUROPE'S DIESEL AND JET FUEL"], tr='push')
S('w_space', """N@C3-12 East and Southern Africa had it worse.""", ['worse'], mode='map', stamp=['EAST AND SOUTHERN AFRICA'], tr='whip')
S('w_space', """N@C3-13 About three quarters of their imported fuel came from the Middle East.""", ['three', 'Middle'], mode='east', tr='snap')
S('w_space', """N@C3-14 Airlines changed routes. Pilots counted every litre.""", ['changed', 'counted'], mode='swerve', tr='push')
S('w_airport', """K We have planes. We have passengers.
S And fuel?
K We have planes. We have passengers.~""", mode='duo', cast=[['pilot', 'mgr', 'K'], ['fueler', 'asst', 'S']], tr='snap')
S('w_space', """N@C3-18 The world needed fuel from somewhere else.""", ['world', 'somewhere'], mode='globe', tr='push')
S('w_space', """N@C3-19 Somewhere outside the Gulf, with a giant refinery running at full speed.""", ['outside', 'giant'], mode='africa')
S('w_space', """N@C3-20 With ships that never need to pass through Hormuz.""", ['never', 'Hormuz'], mode='lekki')
S('w_space', """T Me? You are looking for me?~""", mode='lekki', tr='snap')
S('card', """N@C3-21 And the phones in Lekki started ringing.~""", punch=4)

CH('Everybody Calls Lagos')
S('w_dock', """N@C4-01 Within weeks, Nigeria's fuel exports more than doubled.""", ['exports', 'doubled'], mode='wide', corner=['MORE THAN DOUBLED', 1, 'FUEL EXPORTS'])
S('w_dock', """N@C4-02 About one hundred thousand barrels a day in February.""", ['one', 'February'], mode='board', board={'cargo': {'type': 'rows', 'title': 'FUEL EXPORTS, BARRELS A DAY', 'rows': [['FEBRUARY', '~100,000', 0]]}}, tr='push')
S('w_dock', """N@C4-03 About two hundred and fourteen thousand in March.""", ['two', 'March'], mode='board', board={'cargo': {'type': 'rows', 'title': 'FUEL EXPORTS, BARRELS A DAY', 'rows': [['FEBRUARY', '~100,000'], ['MARCH', '~214,000', 0]]}})
S('w_space', """N@C4-04 Shipments to other African countries nearly tripled.""", ['Shipments', 'tripled'], mode='tripled', corner=['NEARLY x3', 1, 'SHIPMENTS TO AFRICA'], tr='whip')
S('w_space', """N@C4-05 Twelve cargoes went to Ivory Coast, Cameroon, Tanzania, Ghana and Togo.""", ['Ivory', 'Cameroon', 'Tanzania', 'Ghana', 'Togo'], mode='cargoes', corner=['12 CARGOES', 0])
S('w_space', """N@C4-06 Tanzania became the first buyer in East Africa.""", ['Tanzania', 'first'], mode='tanzania', corner=['FIRST IN EAST AFRICA', 1])
S('w_dock', """J Tanzania? That is the other side of Africa!
O Ships go around.
J Around the whole continent?
O Fuel is fuel, my brother.~""", mode='duo', cast=[['d1', 'jj', 'J'], ['d2', 'oo', 'O']], tr='snap')
S('w_office', """N@C4-07 South Africa, Ghana and Kenya contacted the refinery too.""", ['South', 'Ghana', 'Kenya'], mode='desks', board={'m0': {'type': 'text', 'title': 'CALLING', 'lines': ['SOUTH AFRICA'], 'evs': [0]}, 'm1': {'type': 'text', 'title': 'CALLING', 'lines': ['GHANA'], 'evs': [1]}, 'm2': {'type': 'text', 'title': 'CALLING', 'lines': ['KENYA'], 'evs': [2]}}, tr='push')
S('w_office', """L Line one is Ghana.
E Line two is South Africa.
L Line three?
E Kenya. Everybody wants fuel.~""", mode='duo', cast=[['s1', 'lola', 'L'], ['s2', 'emeka', 'E']], tr='snap')
S('presser', """N@C4-08 Dangote summed up the mood in one sentence.""", ['mood', 'sentence'], tr='snap')
S('card', """N@C4-09 Right now, it is not about pricing. It is about availability.~""", punch=7, src='Aliko Dangote, March 2026')
S('w_street', """N@C4-10 Think of a generator seller during a long blackout.""", ['generator', 'blackout'], mode='gen', cam='gen', cast=[['gen', 'nb1']], tr='snap')
S('w_street', """N@C4-11 Nobody asks him for a discount. They just ask him if he has more generators to sell to them.""", ['discount', 'generators'], mode='gen', cam='gen', cast=[['gen', 'nb1', None, {'smile': 0.7}], ['gen2', 'cust']], corner=['NO DISCOUNT', 0])
S('w_street', """R Oga, how much for this generator?
J Price does not matter today. Do you want it or not?
R I want two.~""", mode='gen', cam='gen', cast=[['gen', 'nb1', 'J', {'smile': 0.6}], ['gen2', 'cust', 'R']], tr='snap')
S('hero', """N@C4-12 Then Europe called.""", ['Europe'], mode='eucall', tr='whip')
S('planes', """N@C4-13 Europe's planes needed jet fuel.""", ['planes', 'jet'], mode='empty', tr='push')
S('w_dock', """N@C4-14 In April, the refinery's exports hit a record three hundred and forty-one thousand barrels a day.""", ['April', 'record'], mode='board', board={'cargo': {'type': 'num', 'title': 'EXPORTS IN APRIL, BARRELS A DAY', 'a': 0, 'b': 341000, 'ev': 1, 'sub': 'A RECORD'}}, tr='snap')
S('w_dock', """J Another ship?
O Another ship.
J Where to?
O Anywhere that cannot get fuel from the Gulf.~""", mode='duo', cast=[['d1', 'jj', 'J'], ['d2', 'oo', 'O']], tr='snap')
S('w_office', """N@C4-15 And that was just over half of everything it produced.""", ['half'], mode='wall', board={'wall': {'type': 'pie', 'title': 'WHERE THE FUEL WENT, APRIL', 'frac': 0.52, 'ev': 0, 'label': 'EXPORTED'}})
S('w_space', """N@C4-16 By the second quarter, it was sending about eighty thousand barrels of jet fuel a day to Europe.""", ['second', 'Europe'], mode='pipeline', corner=['80,000', 1, 'BARRELS OF JET FUEL A DAY'], tr='push')
S('w_dock', """N@C4-17 That is roughly twelve million litres. Every day.""", ['twelve', 'Every'], mode='board', board={'cargo': {'type': 'num', 'title': 'LITRES OF JET FUEL TO EUROPE', 'a': 0, 'b': 12000000, 'ev': 0, 'sub': 'EVERY DAY'}}, tr='snap')
S('w_dock', """J Twelve million litres. Every day.
O To where?
J Europe.
O Europe is drinking from Lekki now?~""", mode='duo', cast=[['d1', 'jj', 'J'], ['d2', 'oo', 'O']], tr='snap')
S('w_airport', """N@C4-18 Enough to fuel close to five hundred mid-size passenger jets.""", ['five', 'jets'], mode='takeoff', corner=['~500 JETS', 0, 'FUELLED EVERY DAY'])
S('w_airport', """W Jet fuel from Lekki, Captain.
Q Lekki? Is that near London?
W No. But this year, London is very near Lekki.~""", mode='duo', cast=[['pilot', 'pilot', 'Q'], ['fueler', 'sule', 'W']], tr='snap')
S('podium', """N@C4-19 For a stretch of twenty twenty-six, it was Europe's biggest jet fuel supplier.""", ['stretch', 'biggest'], tr='push')
S('skit', """P Captain, where is this fuel from?
Q Lagos.
P Is that a good thing?
Q Today, it is the only thing.~""", set='cabin', a='pass', b='pilot', tr='snap')
S('fert', """N@C4-24 It was not only fuel.""", ['only'], mode='plant', tr='whip')
S('fert', """N@C4-25 Before the war, about a fifth of the world's fertiliser exports passed through Hormuz.""", ['fifth', 'Hormuz'], mode='stuck')
S('fert', """N@C4-26 So buyers turned to Dangote's urea, including buyers in Brazil.""", ['urea', 'Brazil'], mode='brazil')
S('score', """N@C4-27 Nigeria's trade figures went wild.""", ['wild'], mode='wild', tr='push')
S('score', """N@C4-28 The first quarter brought the biggest trade surplus on record.""", ['biggest', 'record'], mode='record')
S('score', """N@C4-29 March alone brought in eight point eight trillion naira of exports. The best single month in recent history.""", ['eight', 'best'], mode='barrow', tr='snap')
S('w_exchange', """O Biggest trade surplus on record.
J Thanks to one refinery and one war.
O Shh. Don't thank the war.~""", mode='duo', cast=[['t1', 'jj', 'J'], ['t2', 'oo', 'O']], tr='snap')
S('w_table', """N@C4-30 In April, a ceasefire paused the fighting.""", ['ceasefire'], mode='ceasefire', stamp=['APRIL 2026'], tr='whip')
S('w_table', """N@C4-31 Iran said the strait was open again. Ships still moved slowly.""", ['open', 'slowly'], mode='reopen')
S('w_table', """J Ceasefire! Is it over?
L The guns stopped. The ships are still nervous.
J So prices fall?
L Slowly. Like the ships.~""", mode='skit', cast=[['a1', 'jj', 'J'], ['a2', 'lola', 'L']], tr='snap')
S('card', """N@C4-32 For the refinery, that was good news. For the pump in Lagos, it was another story.~""", punch=7)

CH('The Bill Comes Home')
S('w_street', """N@C5-01 Now, back to that gate in March.""", ['gate'], mode='gate2', cam='gatecrowd', stamp=['LAGOS', '2 MARCH 2026'])
S('w_street', """N@C5-02 On the second of March, crude passed eighty dollars and the refinery stopped loading petrol.""", ['eighty', 'stopped'], mode='sign', corner=['$80+', 0, 'CRUDE'], tr='snap')
S('w_street', """W They stopped loading.
J Since when?
W Since crude passed eighty dollars.
J So we sleep here tonight?~""", mode='gate2', cam='gatecrowd', cast=[['gate1', 'sule', 'W'], ['gate2', 'jj', 'J'], ['gate3', 'g1'], ['gate4', 'g2']], tr='snap')
S('w_street', """N@C5-03 Then it raised its gate price from seven hundred and seventy-four to eight hundred and seventy-four naira.""", ['raised', 'eight'], p=[774, 874], ro=1, mode='station', day=1, dry=1, tr='push')
S('w_street', """N@C5-04 A few days later, nine hundred and ninety-five naira.""", ['nine'], p=[874, 995], ro=0, mode='station', day=1, dry=1)
S('w_street', """N@C5-05 Then one thousand one hundred and seventy-five naira.""", ['one'], p=[995, 1175], ro=0, sweat=1, mode='station', day=1, dry=1)
S('w_street', """D One thousand one hundred and seventy-five!
A Oga, breathe.
D I am breathing. It is my wallet that stopped breathing.~""", mode='skit2', cam='skit', day=1, dry=1, cast=[['kunle', 'kunle', 'D', {'sweat': 1, 'brow': -1}], ['att', 'att', 'A']], tr='snap')
S('w_street', """N@C5-06 When crude dipped, it came down to one thousand and seventy-five naira.""", ['dipped', 'down'], p=[1175, 1075], ro=1, mode='station', day=1, dry=1)
S('w_street', """N@C5-07 But the war went on.""", ['war'], p=[1075], sweat=1, mode='station', day=1, dry=1)
S('w_street', """N@C5-08 By the twenty-first of March, the gate price was one thousand two hundred and seventy-five naira.""", ['twenty-first', 'one'], p=[1075, 1275], ro=1, sweat=1, mode='station', day=1, dry=1)
S('w_street', """D Twelve seventy-five?!
A Oga, I just work here.
D Who decides this price?
A The war, Oga. The war.~""", mode='skit2', cam='skit', day=1, dry=1, cast=[['kunle', 'kunle', 'D', {'brow': -1, 'sweat': 1}], ['att', 'att', 'A']], tr='snap')
S('w_street', """N@C5-09 Reuters reported that pump prices in Nigeria rose about sixty-five percent.""", ['Reuters', 'sixty-five'], mode='boards', day=1, dry=1, billboards=1, corner=['+65%', 1, 'PUMP PRICES, REUTERS'], board={'bb0': {'type': 'text', 'title': 'PETROL', 'lines': ['UP'], 'size': 0.3}, 'bb1': {'type': 'text', 'title': 'PETROL', 'lines': ['UP'], 'size': 0.3}, 'bb2': {'type': 'text', 'title': 'PETROL', 'lines': ['UP'], 'size': 0.3}}, tr='push')
S('w_street', """N@C5-10 In some places, a litre hit one thousand three hundred naira.""", ['litre', 'one'], mode='boards', day=1, dry=1, billboards=1, board={'bb0': {'type': 'num', 'title': 'SOME PLACES', 'a': 1300, 'b': 1300, 'pre': 'N', 'sub': 'A LITRE', 'col': '#ff7a6a'}, 'bb1': {'type': 'num', 'title': 'SOME PLACES', 'a': 1300, 'b': 1300, 'pre': 'N', 'sub': 'A LITRE', 'col': '#ff7a6a'}, 'bb2': {'type': 'num', 'title': 'SOME PLACES', 'a': 1300, 'b': 1300, 'pre': 'N', 'sub': 'A LITRE', 'col': '#ff7a6a'}}, tr='whip')
S('w_street', """N@C5-11 Picture your transport fare.""", ['transport'], mode='busstop', day=1, dry=1, bus=1, cast=[['bus1', 'cond'], ['bus2', 'bpass'], ['bus3', 'nb2']], tr='snap')
S('street', """N@C5-12 Your bread, your generator, your rent.""", ['bread', 'generator', 'rent'], mode='items')
S('w_market', """B Stew is up again.
R Mama T, again?
B My gas is up. My transport is up. Everything is up.
R Except my salary.~""", mode='buka', cast=[['mama', 'mamat', 'B'], ['buyer', 'cust', 'R']], tr='snap')
S('w_street', """C Fare don change o!
R Again?
C Go and ask Iran.~""", mode='busstop', day=1, dry=1, bus=1, cast=[['bus1', 'cond', 'C'], ['bus2', 'bpass', 'R']], tr='snap')
S('crowdq', """N@C5-16 Many Nigerians asked a fair question.""", ['fair'], mode='crowd', tr='push')
S('crowdq', """N@C5-17 We have the oil. We have the refinery. So why are we paying world prices?""", ['oil', 'refinery', 'world'], mode='question')
S('crowdq', """N@C5-18 Labour unions asked the same thing.""", ['same'], mode='union', tr='snap')
S('w_compound', """Y Daddy, why is the generator off?
U Fuel is expensive.
Y But we have a refinery.
V Ask your father.
U Ask the world price.~""", mode='trio', cast=[['papa', 'nb1', 'U'], ['mama', 'nb2', 'V'], ['kid', 'kid', 'Y']], tr='snap')
S('hero', """N@C5-19 The refinery's answer was this.""", ['answer'], mode='podium', tr='whip')
S('w_hall', """N@C5-20 Its chief executive, David Bird, said it was not insulated from global oil prices.""", ['David', 'insulated'], mode='podium', cast=[['podium', 'bird', None, {'base': 'hold'}]], stamp=['DAVID BIRD', 'CHIEF EXECUTIVE'], tr='snap')
S('bird', """N@C5-21 It buys crude at international benchmark prices.""", ['benchmark'], mode='brent')
S('bird', """N@C5-22 When crude goes up, its costs go up.""", ['crude', 'costs'], mode='arrows')
S('w_site', """T I buy crude at world prices, like everybody.
E So when crude goes up...
T My costs go up. Simple.~""", mode='done', cam='tank', cast=[['tank', 'TANK', 'T', {}], ['tp', 'emeka', 'E']], tr='snap')
S('club', """N@C5-23 Think of a Lagos football club that signs players in Europe.""", ['football', 'players'], mode='office', tr='push')
S('club', """N@C5-24 It plays in Lagos. But its wage bill follows Europe.""", ['Lagos', 'wage'], mode='pitch', tr='snap')
S('flip', """N@C5-25 And there is another side.""", ['another'], tr='flip')
S('pie', """N@C5-26 Last year, imports covered about sixty percent of Nigeria's petrol.""", ['imports', 'sixty'], mode='imp60')
S('pie', """N@C5-27 This year, it was just over twenty percent.""", ['twenty'], mode='imp20')
S('w_office', """E Only about twenty percent imported this year.
L Down from sixty.
E So when the world ran short of fuel?
L We were not begging for cargoes. That is the argument.~""", mode='duo', cast=[['s1', 'lola', 'L'], ['s2', 'emeka', 'E']], tr='snap')
S('auction', """N@C5-28 Supporters say that is why Nigeria was not fighting Europe and Asia for imported cargoes.""", ['Supporters', 'fighting'], mode='empty', tr='push')
S('critic', """N@C5-29 Critics say a Nigerian refinery should mean Nigerian prices.""", ['Critics', 'prices'], tr='whip')
S('w_market', """R A Nigerian refinery should mean Nigerian prices.
B Then who pays the world price for the crude?
R ...Not me.
B Not me either.~""", mode='buka', cast=[['mama', 'mamat', 'B'], ['buyer', 'cust', 'R']], tr='snap')
S('vote', """N@C5-30 What do you think? Did the refinery protect Nigeria in the war, or profit from it? Tell me in the comments.~""", ['protect', 'profit'], q='COMMENT WAR', a='PROTECTED|NIGERIA', b='PROFITED|FROM IT')

CH('The Money Pile')
S('w_office', """N@C6-01 So in September, the refinery opened its books to the public.""", ['September', 'books'], mode='wall', stamp=['SEPTEMBER 2026'], board={'wall': {'type': 'text', 'title': 'THE REFINERY OPENS ITS BOOKS', 'lines': ['PROSPECTUS'], 'evs': [1], 'hi': 0}})
S('w_office', """E Why are we showing everyone our numbers?
L Because we are about to sell shares.
E So people can look inside the tank?
L Exactly. Shareholders want to see everything.~""", mode='duo', cast=[['s1', 'lola', 'L'], ['s2', 'emeka', 'E']], tr='snap')
S('money', """N@C6-02 Well, it had to, because it was about to sell shares.""", ['shares'], mode='ipo', tr='snap')
S('w_office', """N@C6-03 First half of twenty twenty-six: one point eight two billion dollars in profit.""", ['First', 'one'], mode='wall', board={'wall': {'type': 'num', 'title': 'PROFIT, FIRST HALF 2026', 'a': 0, 'b': 1.82, 'dec': 2, 'pre': '$', 'suf': 'B', 'ev': 1}}, tr='push')
S('money', """N@C6-04 Then came the nine-month numbers.""", ['numbers'], mode='flip', tr='snap')
S('w_office', """N@C6-05 Revenue: twenty-two point four eight billion dollars. Up from nine point one nine billion a year before.""", ['Revenue', 'nine'], mode='wall', board={'wall': {'type': 'rows', 'title': 'REVENUE, NINE MONTHS', 'rows': [['2026', '$22.48B', 0], ['A YEAR BEFORE', '$9.19B', 1]]}})
S('w_office', """N@C6-06 Four point seven three billion dollars in profit.""", ['Four', 'profit'], mode='wall', board={'wall': {'type': 'num', 'title': 'PROFIT, NINE MONTHS', 'a': 0, 'b': 4.73, 'dec': 2, 'pre': '$', 'suf': 'B', 'ev': 0}}, tr='snap')
S('w_office', """E Four point seven three billion?
L In nine months.
E Last year we were counting losses.
L This year we are counting zeros.~""", mode='duo', cast=[['s1', 'lola', 'L'], ['s2', 'emeka', 'E']], tr='snap')
S('money', """N@C6-07 The same nine months the year before? A loss of one hundred and seventeen million.""", ['same', 'loss'], mode='red')
S('money', """N@C6-08 Four point seven three billion in nine months is about seventeen million dollars a day.""", ['nine', 'seventeen'], mode='vending', tr='push')
S('money', """N@C6-09 About seven hundred thousand dollars an hour.""", ['seven', 'hour'], mode='clock', tr='snap')
S('money', """N@C6-10 About twelve thousand dollars every minute you have been watching this.""", ['twelve', 'watching'], mode='timer')
S('w_compound', """Y Daddy, how much did the refinery make while I brushed my teeth?
U About twelve thousand dollars a minute.
Y I brushed for three minutes.
V Then go and brush again.~""", mode='trio', cast=[['papa', 'nb1', 'U'], ['mama', 'nb2', 'V'], ['kid', 'kid', 'Y']], tr='snap')
S('hero', """N@C6-11 And the red plaster finally came off.""", ['plaster', 'off'], mode='peel', tr='whip')
S('scale', """N@C6-12 A year earlier, it owed one point seven three billion dollars more than it held in cash.""", ['owed', 'cash'], mode='debt', tr='push')
S('scale', """N@C6-13 Now it had six hundred and fifty million dollars more cash than debt.""", ['six', 'debt'], mode='cash')
S('w_site', """T Look. No plaster.
E Don't get too comfortable.
T Why?
E Wars end.~""", mode='done', cam='tank', cast=[['tank', 'TANK', 'T', {'smile': 0.8}], ['tp', 'emeka', 'E']], tr='snap')
S('money', """N@C6-14 OilPrice dot com put the reason in four words.""", ['reason', 'four'], mode='paper', tr='snap')
S('card', """N@C6-15 The Iran war helped.~""", punch=0, src='OilPrice.com, October 2026')
S('gap', """N@C6-16 Think of a roadside tea seller. Bread and egg cost him one price, and the sandwich sells for more. That gap is his margin.""", ['tea', 'sandwich', 'margin'], mode='tea', tr='push')
S('gap', """N@C6-17 A refinery's margin is the gap between what the crude costs and what its fuel sells for.""", ['gap', 'fuel'], mode='refinery', tr='snap')
S('gap', """N@C6-18 In twenty twenty-six, diesel and jet fuel prices pulled that gap wide open.""", ['diesel', 'wide'], mode='stretch')
S('hero', """N@C6-19 And at the very top of that wave, Dangote decided to sell a slice.~""", ['top', 'slice'], mode='cake', tr='push')

CH('A Slice for Everyone')
S('w_exchange', """N@C7-01 On the fourteenth of September, the IPO opened.""", ['fourteenth', 'opened'], mode='wide', stamp=['LAGOS', '14 SEPTEMBER 2026'])
S('exchange', """N@C7-02 An IPO is when a private company sells shares to the public for the first time.""", ['private', 'public'], mode='cake', tr='snap')
S('exchange', """N@C7-03 Buy a share, and you own a tiny piece of the refinery.""", ['share', 'tiny'], mode='crumb')
S('w_exchange', """J If I buy one share, which part do I own?
O A tiny piece of everything.
J Even the big column?
O A very, very small slice of it.~""", mode='duo', cast=[['t1', 'jj', 'J'], ['t2', 'oo', 'O']], tr='snap')
S('w_exchange', """N@C7-04 The price: five hundred and twenty-five naira a share.""", ['five'], mode='ticker', board={'ticker': {'type': 'ticker', 'sym': 'IPO PRICE', 'vals': [525], 'base': 0, 'sub': 'A SHARE'}})
S('w_compound', """U Five hundred and twenty-five naira for one share.
V For a piece of a refinery?
Y Can I buy the flare?~""", mode='trio', cast=[['papa', 'nb1', 'U'], ['mama', 'nb2', 'V'], ['kid', 'kid', 'Y']], tr='snap')
S('apps', """N@C7-05 Demand was so heavy that some Nigerian investment apps struggled to cope with the traffic.""", ['heavy', 'struggled'], tr='push')
S('cal', """N@C7-06 The deadline was pushed to the twenty-seventh of October.""", ['deadline', 'October'], a='13', b='27', top='OCT', tr='snap')
S('w_exchange', """N@C7-07 And in the end, about three point six nine million people applied.""", ['three', 'applied'], mode='frenzy', cam='floor', corner=['3.69 MILLION', 0, 'PEOPLE APPLIED'], tr='whip')
S('w_exchange', """J Three point six nine million people applied.
O For one refinery?
J Everybody wants a slice.~""", mode='duo', cast=[['t1', 'jj', 'J'], ['t2', 'oo', 'O']], tr='snap')
S('w_space', """N@C7-08 From all fifty-four countries in Africa.""", ['fifty-four'], mode='lights', corner=['54 OF 54', 0, 'AFRICAN COUNTRIES'], tr='push')
S('mountain', """N@C7-09 They asked for five point eight five trillion naira worth of shares.""", ['five', 'shares'], mode='pile', tr='snap')
S('mountain', """N@C7-10 They finally took about two point eight trillion.""", ['took', 'two'], mode='vault')
S('hero', """N@C7-11 More than two billion dollars. Africa's biggest IPO ever.""", ['two', 'biggest'], mode='crown', tr='push')
S('envelope', """N@C7-12 And Dangote even promised dividends paid in dollars.""", ['dividends', 'dollars'], mode='promise', tr='snap')
S('w_compound', """U Dividends in dollars!
V How much will you get?
U Enough for a cold drink. But in dollars.~""", mode='trio', cast=[['papa', 'nb1', 'U'], ['mama', 'nb2', 'V'], ['kid', 'kid', 'Y']], tr='snap')
S('w_compound', """U I bought refinery shares.
V How many?
U Enough to own one tap.
V Which tap?
U Don't ask me questions.~""", mode='trio', cast=[['papa', 'nb1', 'U'], ['mama', 'nb2', 'V'], ['kid', 'kid']], tr='snap')
S('calc', """N@C7-18 Not everyone was cheering.""", ['cheering'], mode='quiet', tr='push')
S('calc', """N@C7-19 Accountant and writer Feyi Fawehinmi argued buyers were paying a lot for each dollar of the refinery's earnings.""", ['Fawehinmi', 'earnings'], mode='calc')
S('calc', """N@C7-20 In plain words, those profits came in a war year. Will they repeat in peace?""", ['war', 'peace'], mode='calendars', tr='snap')
S('w_office', """L Profits from a war year.
E And next year?
L Maybe peace.
E Peace is good.
L For people, yes. For margins, not so much.~""", mode='duo', cast=[['s1', 'lola', 'L'], ['s2', 'emeka', 'E']], tr='snap')
S('w_exchange', """N@C7-21 On the first of December, the shares started trading in Lagos.""", ['December', 'trading'], mode='bell', cast=[['bell', 'mgr'], ['bell2', 'lola']], stamp=['LAGOS', '1 DECEMBER 2026'], tr='push')
S('w_exchange', """N@C7-22 Shares went up to about six hundred and eighty-two naira and fifty kobo.""", ['up', 'six'], mode='ticker', board={'ticker': {'type': 'ticker', 'vals': [525, 682.5], 'dec': 1, 'base': 525, 'sub': 'DAY ONE HIGH'}}, tr='snap')
S('w_exchange', """N@C7-23 The first day closed at six hundred and twenty-nine naira, up almost twenty percent.""", ['six', 'twenty'], mode='ticker', board={'ticker': {'type': 'ticker', 'vals': [682.5, 629], 'dec': 1, 'base': 525, 'sub': 'CLOSE: UP 19.8%'}})
S('w_exchange', """J Up almost twenty percent on day one!
O Buy?
J Already bought.
O Sell?
J Never!~""", mode='duo', cast=[['t1', 'jj', 'J'], ['t2', 'oo', 'O']], tr='snap')
S('envelope', """N@C7-24 That same day, Dangote announced an interim dividend of two point zero five trillion naira.""", ['interim', 'two'], mode='rain', tr='push')
S('w_table', """N@C7-25 And that same day, oil jumped nearly five percent.""", ['oil', 'five'], mode='board', board={'wall': {'type': 'num', 'title': 'BRENT CRUDE, $ A BARREL', 'a': 90, 'b': 94.8, 'pre': '$', 'dec': 1, 'ev': 1, 'sub': '+5% IN A DAY'}}, tr='whip')
S('w_table', """N@C7-26 Iran said three tankers had hit mines in the Strait of Hormuz.""", ['three', 'mines'], mode='mines', tr='snap')
S('w_table', """N@C7-27 So the war story was not over yet.""", ['over'], mode='creak')
S('w_exchange', """N@C7-28 Then the shares slid. Five losing days in a row.""", ['slid', 'Five'], mode='red', cam='ticker', board={'ticker': {'type': 'ticker', 'vals': [629, 601, 530], 'ro': 0, 'base': 629, 'sub': 'FIVE LOSING DAYS'}}, tr='push')
S('w_exchange', """N@C7-29 On the eleventh of December, they closed at five hundred and thirty naira. Huh? Just five naira above IPO price.""", ['eleventh', 'five', 'above'], mode='red', cam='ticker', board={'ticker': {'type': 'ticker', 'vals': [530], 'base': 600, 'sub': 'IPO PRICE WAS N525'}})
S('w_exchange', """O Five hundred and thirty.
J I said never sell.
O And now?
J Now I say, never look.~""", mode='duo', cast=[['t1', 'jj', 'J'], ['t2', 'oo', 'O']], tr='snap')
S('hero', """N@C7-30 On paper, Dangote's own stake lost about seven point six billion dollars from that first close. He still owns about eighty-three point six percent.""", ['stake', 'eighty-three'], mode='wobble', tr='snap')
S('w_exchange', """J Seven point six billion dollars, gone.
O On paper.
J Is paper money real?
O Only when you sell.~""", mode='duo', cast=[['t1', 'jj', 'J'], ['t2', 'oo', 'O']], tr='snap')
S('card', """N@C7-31 But the market was asking one question. What happens when the war ends?~""", punch=7)

CH('When the Strait Opens')
S('verdict', """N@C8-01 So, did the war in Iran make a Nigerian refinery rich?""", ['rich'], n=0)
S('verdict', """N@C8-02 Partly, yes.""", ['Partly'], n=1, tr='snap')
S('verdict', """N@C8-03 The war pushed fuel prices and margins up, and the refinery sold into a world that was short.""", ['pushed', 'short'], n=1)
S('verdict', """N@C8-04 But the war did not build it.""", ['build'], n=2, tr='snap')
S('w_site', """J People say the war built this place.
E Did it?
J You tell me.
E I was here for ten years. The war was here for nine months.~""", mode='done', cam='duo', cast=[['emeka', 'jj', 'J'], ['lola', 'emeka', 'E']], tr='snap')
S('w_site', """N@C8-05 Ten years of construction did. A twenty billion dollar bet did.""", ['Ten', 'twenty'], mode='build', cam='build', corner=['$20 BILLION', 1, 'AND TEN YEARS'], tr='push')
S('build', """N@C8-06 A three thousand tonne part crawling down a Lagos road did.""", ['three', 'road'], mode='trailer', tr='whip')
S('auction', """N@C8-07 If it had not been running in February, Nigeria would have been in the queue with everyone else.""", ['February', 'queue'], mode='queue', tr='push')
S('verdict', """N@C8-08 And Nigerians paid a real price this year.""", ['real'], n=3, tr='snap')
S('w_market', """R So who paid?
B We did. At the pump, at the market, in the bus.
R And the refinery?
B The refinery got paid.~""", mode='buka', cast=[['mama', 'mamat', 'B'], ['buyer', 'cust', 'R']], tr='snap')
S('verdict', """N@C8-09 Both things are true.""", ['Both'], n=4)
S('w_compound', """Y So was the war good or bad for us?
U For the refinery, good. For our pocket, painful.
V Both things, my son.~""", mode='trio', cast=[['papa', 'nb1', 'U'], ['mama', 'nb2', 'V'], ['kid', 'kid', 'Y']], tr='snap')
S('w_table', """N@C8-10 Now the door is slowly opening.""", ['slowly'], mode='dawn', tr='push')
S('w_table', """N@C8-11 By December, Middle East crude exports were back near their pre-war level, about seventeen million barrels a day.""", ['back', 'seventeen'], mode='flow', corner=['~17 MILLION', 1, 'BARRELS A DAY, BACK'])
S('w_table', """N@C8-12 Brent was near eighty-six dollars. Still well above January. Far below the March peak.""", ['eighty-six', 'above', 'below'], mode='board', board={'wall': {'type': 'num', 'title': 'BRENT CRUDE, $ A BARREL', 'a': 119, 'b': 86, 'pre': '$', 'ev': 0, 'sub': 'DECEMBER 2026'}}, tr='snap')
S('w_dock', """J Ships are moving through the strait again.
O So less work for us?
J Less panic. Not less work.~""", mode='duo', cast=[['d1', 'jj', 'J'], ['d2', 'oo', 'O']], tr='snap')
S('gap', """N@C8-13 Calmer markets mean thinner margins.""", ['thinner'], mode='shrink', tr='push')
S('w_site', """N@C8-14 So the refinery's next bet is size.""", ['size'], mode='done', cam='aerial', corner=['NEXT BET: SIZE', 0], tr='snap')
S('w_site', """N@C8-15 It plans to double, to one point four million barrels a day, by twenty twenty-nine.""", ['double', 'one'], mode='done', cam='aerial', corner=['1.4 MILLION', 1, 'BARRELS A DAY BY 2029'])
S('w_site', """T One point four million barrels a day.
E You will need a bigger appetite.
T I was born hungry.~""", mode='done', cam='tank', cast=[['tank', 'TANK', 'T', {'smile': 0.7}], ['tp', 'emeka', 'E']], tr='snap')
S('hero', """N@C8-16 That would put it among the biggest refineries on the planet.""", ['biggest', 'planet'], mode='globe', tr='push')
S('gate', """N@C8-17 Back to the tanker driver at the gate in March.""", ['tanker'], mode='wait', tr='whip')
S('w_street', """N@C8-18 The gate is open now.""", ['open'], mode='open', cam='gateday', day=1, dry=1)
S('w_street', """W The gate is open.
J Finally. Load us.
W Let us go, before the news changes again.~""", mode='gate2', cam='gatecrowd', day=1, dry=1, open=1, cast=[['gate1', 'sule', 'W', {'smile': 0.6}], ['gate2', 'jj', 'J'], ['gate3', 'g1']], tr='snap')
S('w_street', """N@C8-19 The pump still reads far more than it did in February.""", ['pump', 'far'], mode='station', day=1, dry=1, p=[774, 1190], ro=1, stamp=['DECEMBER 2026'], tr='push')
S('w_street', """D Still not seven seventy-four.
A Oga, those days are gone.
D Gone where?
A Gone with February, Oga.~""", mode='skit2', cam='skit', day=1, dry=1, cast=[['kunle', 'kunle', 'D'], ['att', 'att', 'A']], tr='snap')
S('w_site', """N@C8-20 The war made the refinery rich in just nine months.""", ['rich', 'nine'], mode='done', cam='tank', dusk=1, cast=[['tank', 'TANK', None, {'smile': 0.5}]], tr='snap')
S('card', """N@C8-21 Making Nigerians rich would take a lot longer time.~""", punch=0)
S('vote', """N@C8-22 So, what do you think? Should Nigeria's own refinery sell petrol to Nigerians below world price? Tell me in the comments. And why do you think so?~""", ['refinery', 'below'], q='COMMENT WAR', a='YES|BELOW WORLD', b='NO|WORLD PRICE')
S('endcard', '')
