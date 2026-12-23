"""
THE SCRIPT.  TITLE: What Really Happened to Nokia and BlackBerry
Fingerprint 604417283: entry = an object (the drawer); lens = the losers; structure = two timelines that meet;
comparison worlds = a toll bridge, a street market, building a house, moving house; cast = two old phones + a repair technician.

S(scene, lines, w=[event words], **options)
Each line is "WHO text".  N narrator, K the Nokia-style phone, Y the BlackBerry-style phone, A Ada the repair technician,
X the glass phone, G and M extra people.  A line ending in ~ gets a longer breath, ^ a long hold.
w = words that trigger the things drawn in the scene, in order. Change wording freely, but keep the words listed in w.
"""
SHOTS = []
def S(scene, lines, w=(), **kw):
    SHOTS.append(dict(scene=scene, lines=[l.strip() for l in lines.strip().split('\n')], w=list(w), kw=kw))
def CH(title): S('chapter', '', title=title)

# ------------------------------------------------------------------------------------------------ COLD OPEN
S('drawer', """N Somewhere in your house, there is a drawer.
N Old chargers. A dead torch. One SIM card nobody remembers buying.
N And at the back, face down, a phone that once ruled the world.""", ['chargers', 'torch', 'SIM', 'ruled'])
S('drawer', """K Is it morning?
Y You have been asking me that since twenty fourteen.~""", awake=1)
S('card', """N Two kings. One drawer.~""", punch=2)
S('billion', """N In two thousand and five, one of these companies sold its billionth phone.""", ['billionth'], tr='snap')
S('lagos', """N And it was bought here, in Nigeria.~""", ['Nigeria'], tr='whip')
S('desks', """N The other one got so deep into people's heads that its own users gave it a drug name.
N CrackBerry.~""", ['CrackBerry'], tr='push', label='CRACKBERRY')
S('mountain', """N At the top, that company was worth eighty-three billion dollars.""", ['eighty-three'], who='Y', tag='$83B', top=1)
S('pie', """N And in the summer of two thousand and seven, about half of all the smartphones sold on Earth were Nokias.""", ['half'], frac=.5, title='SMARTPHONES SOLD, MID 2007', lab='NOKIA')
S('spot', """N Today, neither company makes a phone.
Y Excuse me?
K He means you.
N Both of you.~""", ['neither'], tr='whip')
S('stage', """N Ask anyone who did this, and you get one word. iPhone.~""", ['iPhone'], slab=1)
S('rise', """N That answer has a hole in it. BlackBerry kept growing after the iPhone arrived.
N Its record number of users came almost six years after Apple showed that phone.""", ['growing', 'six'], tr='push', a='2007', b='2012', va='10M', vb='80M')
S('wallpeek', """N One more detail should bother you. Both companies are alive. Both are making a profit.
N And there is a fair chance that you used one of them today, without knowing it.~""", ['alive', 'profit', 'today'])
S('shop', """A Who is talking inside my drawer?
K Madam, we would like to speak to the manager.
A I am the manager.
Y Then tell us. Who replaced us?
A Sit down. Both of you. This will take a while.^""", tr='portal', open=1)

# ------------------------------------------------------------------------------------------------ 1
CH('Paper, boots, phones')
S('mill', """N Eighteen sixty-five. A mining engineer named Fredrik Idestam builds a mill beside a river in Finland.
N It grinds wood into pulp, and pulp into paper.""", ['river', 'paper'], label='FINLAND, 1865', tr='snap')
S('mill', """N A few years later, a second mill goes up near a small town. The town is called Nokia.~""", ['Nokia'], sign='NOKIA')
S('row', """N Over the next hundred years, that name lands on almost everything.
N Toilet paper. Rubber boots. Car tyres. Cables. Television sets.""", ['Toilet', 'boots', 'tyres', 'Cables', 'Television'], items=['roll', 'boot', 'tyre', 'cable', 'tv'], tr='push')
S('shop', """K I have an uncle who is a boot.
Y That explains your face.""")
S('figure', """N In nineteen ninety-two, the company was struggling, and a new boss walked in. Jorma Ollila.
N He had been running the small phone division. People had talked about selling it. He had advised against it.""", ['Ollila', 'selling'], name='JORMA OLLILA', year='1992', look='ollila', prop='oldphone', tr='whip')
S('yard', """N Then Nokia did something most families would call madness. It sold the furniture and kept the telephone.
N Rubber, gone. Cables, gone. Televisions, gone.""", ['telephone', 'Rubber', 'Cables', 'Televisions'])
S('border', """N Everything now rested on one new idea, a digital system called GSM.
N Before GSM, a phone from one country was often useless in the next one. Think of it as a passport for phones.""", ['GSM', 'useless', 'passport'])
S('race', """N Nokia ran with that passport faster than anyone.
N By nineteen ninety-eight, it had passed Motorola and become the biggest phone maker in the world.
N It kept that crown for more than ten years.~""", ['faster', 'passed', 'crown'], a='NOKIA', b='MOTOROLA', who='K', tr='push')
S('droptest', """N These are the phones people still tell stories about.
N You could drop one down the stairs, apologise to the stairs, and finish your call.~""", ['drop', 'apologise'])
S('warehouse', """N The simplest of them, the Nokia eleven hundred, had buttons, a tiny screen, and a torch on top.
N It sold about two hundred and fifty million units.
N The best-selling iPhone in history, the iPhone six, did about two hundred and twenty-two million.""", ['torch', 'fifty', 'twenty-two'], tr='carry')
S('shop', """K Torch included. No monthly subscription.
A I still sell the batteries.""", foc='K')
S('lagos', """N And then, that billionth phone. Two thousand and five. Nigeria. It was a Nokia eleven hundred.
N For millions of families here, it was the first telephone they ever owned.~""", ['billionth', 'first'], big=1)
S('finland', """N Now look at what one company meant to one small country.
N Finland had about five million people. At the peak, Nokia alone was about four percent of the whole economy.
N It paid nearly a quarter of all the company tax in the country.""", ['small', 'four', 'quarter'], tr='push')
S('street3d', """N Picture one shop on your street, paying a quarter of everybody's bills.
N Wonderful, as long as that shop never has a bad year.~""", ['shop', 'bad'])
S('mountain', """N In the year two thousand, Nokia was valued at roughly three hundred billion euros.
N Nothing in Europe was worth more.""", ['three', 'Europe'], who='K', tag='300B EUR', top=1)
S('inside', """N One small thing, before we leave the party. Inside Nokia's smartphones lived a piece of software called Symbian.
N It was the brain. And it had been designed for small screens and very little memory.
N Put that name in your pocket. We will need it.""", ['Symbian', 'small', 'pocket'], name='SYMBIAN')
S('card', """N Nobody inspects the foundation during the party.^""", punch=4)

# ------------------------------------------------------------------------------------------------ 2
CH('The little red light')
S('snowtown', """N Cross the Atlantic. Waterloo, Canada. Nineteen eighty-four.
N Two engineering students, Mike Lazaridis and Doug Fregin, start a company called Research In Motion.""", ['Waterloo', 'students', 'Research'], label='WATERLOO, CANADA, 1984', tr='snap')
S('figure', """N In nineteen ninety-two, a businessman joins them. Jim Balsillie.
N He puts in a quarter of a million dollars, and he borrows against his own house to do it.""", ['Balsillie', 'house'], name='JIM BALSILLIE', year='1992', look='balsillie', prop='house', tr='whip')
S('shop', """Y My father bet his house on me.
K Mine sold the boots.""")
S('envelope', """N In January nineteen ninety-nine, they launch a small box with a screen and a keyboard. The BlackBerry.
N Until then, email lived on a desk. You went to visit it.
N Now it followed you. Into the taxi. Into the restaurant. Into the bathroom.""", ['BlackBerry', 'desk', 'taxi', 'restaurant', 'bathroom'], tr='push')
S('redlight', """N A tiny red light would blink, and your thumb moved before your brain did.~""", ['blink', 'thumb'])
S('desks', """N Bankers got one. Lawyers got one. Their bosses got two.
N After the attacks of September two thousand and one, governments wanted messages that were reliable and hard to spy on.
N The American government became its biggest customer, with more than half a million devices.""", ['Bankers', 'Lawyers', 'half'], tr='whip', label='500,000+', labw='half')
S('boardroom', """N Meetings changed. Twelve people around a table, and nobody looking up.
G Any questions?
M I replied to your email. The answer is no.~""", ['nobody'], mode='typing')
S('toll', """N But the clever part was hidden. Every BlackBerry email passed through the company's own computers.
N And the phone networks paid a fee for that. Every month. For every user.
N Imagine you build cars, and you also own the bridge. You sell the car once. You collect the toll forever.""", ['computers', 'month', 'once', 'forever'], tr='push')
S('cashgate', """N By twenty ten, that toll was bringing in about eight hundred million dollars every three months.
N More than ninety percent of it was profit.~""", ['eight', 'ninety'], tag='$800M', sub='EVERY 3 MONTHS')
S('card', """N Watch the toll. The toll explains everything.~""", punch=3)
S('mountain', """N In June two thousand and eight, the company was worth eighty-three billion dollars. Nobody in Canada was bigger.""", ['eighty-three', 'Nobody'], who='Y', tag='$83B', top=1, tr='snap')
S('party', """N Then came something no boardroom had planned. It became cool.
N In Lagos, people stopped asking for your number. They asked for your pin.""", ['cool', 'number', 'pin'], tr='flood', sprite='berry')
S('date', """G Hi. Can I have your number?
M Do you have a pin?
G I have a Nokia.
M Drive safely.~""")
S('shop', """K That one hurt.
Y I enjoyed that decade.""", foc='K')
S('chat', """N The pin was your address on BlackBerry Messenger. B B M. Free chat, when every text message cost money.
N You could see that your message was delivered. Worse, you could see that it was read.~""", ['Messenger', 'Free', 'delivered', 'read'])
S('pie', """N By twenty twelve, the company said that one out of every two smartphones in Nigeria was a BlackBerry.
N There was even a Nollywood film about it. BlackBerry Babes.""", ['two', 'Nollywood'], frac=.5, title='SMARTPHONES IN NIGERIA, 2012', lab='BLACKBERRY', col='#5b3a78', extra='film', tr='push')
S('board', """A So let me write this down. One of you had half of the world's smartphones.
A The other one had all the bosses, and all of Lagos.
K Correct.
A And neither of you was worried?
Y Worried about what?^""", ['half', 'bosses', 'worried'], notes=['HALF THE|SMARTPHONES', 'ALL THE|BOSSES', 'WORRIED?'], tr='portal')

# ------------------------------------------------------------------------------------------------ 3
CH('A Tuesday in January')
S('stage', """N January ninth, two thousand and seven. San Francisco.
N Steve Jobs walks onto a stage and holds up a piece of glass.
X Hi. I'm new here.~""", ['stage', 'glass'], slab=1, label='SAN FRANCISCO, 9 JANUARY 2007', tr='snap')
S('flaws', """N On paper, it was easy to laugh at. No keyboard. Slow internet, even for its time. No way to add your own apps. And a very high price.
K And no torch.
Y No buttons? How do you type when you are angry?""", ['keyboard', 'internet', 'apps', 'price', 'torch'], labs=['NO KEYBOARD', 'SLOW INTERNET', 'NO APP SHOP', '$499', 'NO TORCH'])
S('treadmill', """N Mike Lazaridis first saw it on television, while he was running on his treadmill.~""", ['television'], tr='whip')
S('bench', """N That summer, he opened one up to see what was inside.
N He felt that Apple had stuffed a Mac computer into a cellphone.
N The iPhone's software took up about seven hundred megabytes. A BlackBerry ran on thirty-two.""", ['opened', 'Mac', 'seven', 'thirty-two'])
S('compare', """N That is a wardrobe, next to a lunch box.~""", ['wardrobe', 'lunch'], l='700 MB', r='32 MB', lo='wardrobe', ro='lunch')
S('figure', """N His next thought was about the phone networks. A full web browser in every pocket?
N His words were, it's going to collapse the network.""", ['browser', 'collapse'], name='MIKE LAZARIDIS', look='laz', year='2007', quote=["It's going to collapse", 'the network.'], qw='collapse', tr='push')
S('jam', """N And he had a point. The networks of two thousand and seven were narrow roads, and the iPhone was a thousand lorries.
N The roads did jam. But drivers did not throw away the lorry. They shouted for a wider road, and the networks built one.""", ['lorries', 'jam', 'wider'])
S('card', """N He was right about the road. He was wrong about who would widen it.~""", punch=6)
S('appshop', """N Then, in July two thousand and eight, Apple opened a shop inside the glass. The App Store. Five hundred apps in the first days.""", ['shop', 'Five'], n=1, tr='snap')
S('duo', """Y What is an app?
X Everything you forgot to build.~""", a='Y', b='X')
S('giveaway', """N And then, a second shock. Google had a phone brain of its own, Android, and it was free for any company to use.
N Samsung took it. H T C took it. Motorola took it. Later, so did Tecno.
N Suddenly, anybody with a factory could build a smart phone.~""", ['Android', 'Samsung', 'H', 'Motorola', 'Tecno', 'factory'], tr='push')
S('market3d', """N So the whole contest moved. It used to be about who made the best phone.
N Now it was about where the programmers went. A lovely stall on an empty street will lose to a plain stall in a packed market.~""", ['contest', 'lovely', 'packed'])
S('race', """N Watch the numbers. In two thousand and seven, Nokia had about half of the smartphone market.
N By early twenty eleven, it was down to about twenty-seven percent, and sliding.""", ['half', 'twenty-seven', 'sliding'], a='NOKIA', b='TOUCH PHONES', who='K', lose=1, pa='51%', pb='27%')
S('cupboard', """N And this is the part that should keep a manager awake at night.
N According to several reports, Nokia's own engineers had a working touchscreen phone as early as two thousand and four.
N Three years before Apple.
K I had a touchscreen?
A It was in a cupboard.~""", ['engineers', 'four', 'Three'], tr='portal')
S('card', """N So why did they not build it?^""", punch=3)

# ------------------------------------------------------------------------------------------------ 4
CH('Fear on every floor')
S('interview', """N Two researchers, Timo Vuori and Quy Huy, went looking for the answer.
N They sat down with seventy-six people. Managers, engineers, outside experts.
N They found something small, and very hard to repair. People were scared.~""", ['researchers', 'seventy-six', 'scared'], tr='snap')
S('floors', """N Think of the company as a tall building. At the top, leaders were afraid of investors and rivals.
N In the middle, managers were afraid of the top.""", ['investors', 'middle'], mode='fear', tr='push')
S('boardroom', """N People described some leaders shouting at the top of their lungs.
N One manager was told to challenge a bad decision. He said he did not have the courage. He had a family, and small children.~""", ['shouting', 'courage', 'children'], mode='shout')
S('floors', """N So imagine one report, climbing that building.
N On the ground floor it says, Symbian is falling behind.
N One floor up, Symbian has some challenges.
N Next floor, Symbian is improving.
N And when it lands on the top desk, the sun is shining, and the birds are singing.~""", ['climbing', 'falling', 'challenges', 'improving', 'shining'], mode='report')
S('topdesk', """G Wonderful news. Why does the paper smell of smoke?
M New ink, sir.~""")
S('quote', """N One manager later told the researchers, top management was directly lied to.~""", ['directly'], who='A NOKIA MANAGER', ql=['"Top management was', 'directly lied to."'], date='Vuori and Huy study, INSEAD', tr='whip')
S('house', """N Now take Symbian out of your pocket. It really was in trouble.
N It had been built like a small bungalow. Suddenly, the bosses wanted touch. And maps. And a full web browser. And a shop.
N Every new room made the old walls crack.""", ['bungalow', 'touch', 'maps', 'browser', 'shop', 'crack'], tr='push')
S('late', """N Nokia's first big touchscreen phone of that era came out about a year and a half late.
N The next flagship, in two thousand and nine, was remembered inside the company as a total fiasco.~""", ['half', 'fiasco'], stamps=['18 MONTHS LATE', 'FIASCO'])
S('figure', """N There was a replacement brain in the works, called MeeGo. Its team asked for more time. Six months, maybe a year.
N The answer from above was, you have to run faster.~""", ['MeeGo', 'year', 'faster'], name='A TEAM LEADER', look='eng', year='', quote=['"You have to', 'run faster."'], qw='faster', run=1)
S('scale', """N Let us be fair to the people on the top floor. They knew that a new operating system takes years.
N And if you say in public that your software is finished, the shops stop ordering tomorrow morning.
N So they kept quiet, and they pushed harder.""", ['years', 'shops', 'harder'], l='TELL THE TRUTH', r='SELL PHONES', tr='push')
S('dinner', """N You have seen this at a dinner table. How is school? Fine. How was the exam? Fine.
N Everyone keeps eating. And the results arrive in June.~""", ['school', 'exam', 'June'])
S('card', """N Everybody knew. Nobody said it.~""", punch=2)
S('vote', """N So who do you blame more? The bosses who shouted, or the managers who stayed quiet?
N Tell me in the comments. I have an opinion, and I want to see if you can change it.^""", ['bosses', 'managers'], q='WHO IS MORE TO BLAME?', a='THE BOSSES|WHO SHOUTED', b='THE MANAGERS|WHO KEPT QUIET')

# ------------------------------------------------------------------------------------------------ 5
CH('The toll gate')
S('snowtown', """N In Canada, nobody was whispering. They were arguing.""", ['arguing'], label='WATERLOO, 2007', argue=1, tr='snap')
S('order', """N June two thousand and seven. Verizon, one of America's giant phone networks, has missed out on the iPhone.
N So it asks BlackBerry's maker for an iPhone killer. Touchscreen. No keyboard.""", ['Verizon', 'killer', 'Touchscreen', 'keyboard'], who='VERIZON', what=['1 iPHONE KILLER', 'TOUCHSCREEN', 'NO KEYBOARD'])
S('storm', """N Late in two thousand and eight, it arrives, months late. The BlackBerry Storm.
N Its whole screen was one giant button. You did not tap it. You pushed, until it clicked.
Y It was innovation.
K It was a doorbell.~""", ['Storm', 'button', 'pushed', 'clicked'], tr='whip')
S('returns', """N A million were sold in about two months. And then they started coming back.
N Reports say the vast majority had to be replaced.
N According to a book on the company's fall, Verizon wanted around five hundred million dollars for the mess.~""", ['million', 'back', 'replaced', 'five'], tag='$500M')
S('race', """N Verizon went shopping again. This time it threw its marketing money behind Android.
N In one single year, Android's share of American smartphones went from about five percent to more than twenty-three.
N By late twenty eleven it had forty-seven. BlackBerry had sixteen.""", ['Android', 'twenty-three', 'sixteen'], a='BLACKBERRY', b='ANDROID', who='Y', lose=1, pa='16%', pb='47%', tr='push')
S('rise', """N But remember that hole in the story? From head office, the graph still pointed up.
N Nigeria was buying. Indonesia was buying. South Africa was buying. By the end of twenty twelve, there were eighty million users.""", ['up', 'Nigeria', 'Indonesia', 'South', 'eighty'], a='2007', b='2012', va='10M', vb='80M', flags=1)
S('kitchen', """N That is a house with a fire in the kitchen, and a birthday party in the living room.
N Everyone you can see is dancing.~""", ['fire', 'birthday', 'dancing'])
S('chat', """N And BlackBerry was holding one real treasure. B B M. About sixty million people used it every month.
N But it lived behind a wall. To get in, you had to buy the phone.""", ['treasure', 'sixty', 'wall'], wall=1, tr='push')
S('pitch', """N In late twenty ten, an executive named Aaron Brown had a bold idea. Tear down the wall. Put B B M on every phone. iPhone. Android. All of them.
N Jim Balsillie loved it. He pitched it to the heads of a dozen big networks.""", ['wall', 'iPhone', 'Android', 'loved', 'dozen'])
S('toll', """N But the idea had a price. To win the networks over, the company would have to cut its toll.
N The same toll that was making eight hundred million dollars a quarter.
N Give up sure money today, for a maybe tomorrow. Would you sign that?~""", ['cut', 'eight', 'sign'], mode='cut')
S('server', """N While they argued, the bridge itself broke.
N October twenty eleven. A single piece of equipment, called a core switch, fails. Its backup fails too.
N For about three days, across five continents, tens of millions of people lose their messages.~""", ['broke', 'switch', 'backup', 'three'], tr='push')
S('shop', """A I remember that week. My boyfriend thought I was ignoring him.
Y Were you?
A On the second day, yes.~""")
S('globe', """N The thing that made BlackBerry special was that everything went through one door. And now the whole world had seen that door jam.""", ['one', 'jam'])
S('exitdoor', """N In January twenty twelve, the two men at the top stepped down as chief executives.
N The new boss, Thorsten Heins, cancelled the plan to open B B M to everyone.
N In March, Balsillie left the board and sold every share he owned. He gave that cancelled plan as the reason.~""", ['stepped', 'cancelled', 'Balsillie'], tr='whip')
S('figure', """N Then came one last roll of the dice. A brand new touchscreen phone, the Z ten.
N Lazaridis wanted a keyboard phone to go first. In a board meeting, he pointed at the glass one and said, I don't get this.~""", ['dice', 'keyboard', 'get'], name='MIKE LAZARIDIS', look='laz', year='2012', quote=["\"I don't get this.\""], qw='get', prop='slab')
S('unsold', """N It launched in January twenty thirteen. By September, the company was writing off nine hundred and thirty-four million dollars, mostly unsold Z tens.
N Four thousand five hundred people were told to go. Around forty percent of the staff.~""", ['launched', 'nine', 'Four'], tag='-$934M')
S('card', """N It spent six years learning to be an iPhone. By then, everyone had one.~""", punch=9)
S('train', """N And B B M? It finally reached the iPhone and Android in October twenty thirteen. Twenty million downloads in two weeks.
N But the party had already changed houses. Four months later, Facebook agreed to buy a rival chat app called WhatsApp, for about nineteen billion dollars.~""", ['finally', 'Twenty', 'changed', 'nineteen'], tag='$19B', tr='push')
S('shop', """Y Nineteen billion. For blue ticks.
K You had ticks.
Y I had ticks first.~""", foc='Y')
S('scale', """N Would the open plan have saved it? Nobody can prove that. Chat apps are hard to earn money from, and Lazaridis worried about the cost and the risk.
N Those worries were real. But so was the train.""", ['saved', 'risk', 'train'], l='SURE MONEY', r='THE FUTURE')
S('vote', """N So, your turn. Should BlackBerry have kept its keyboard and stayed small? Or dropped it in two thousand and seven, and fought on glass?^""", ['kept', 'dropped'], q='WHAT SHOULD BLACKBERRY HAVE DONE?', a='KEEP THE|KEYBOARD', b='GO ALL GLASS|IN 2007')

# ------------------------------------------------------------------------------------------------ 6
CH('The burning platform')
S('figure', """N Back to Finland. In September twenty ten, Nokia hires a boss from Microsoft. Stephen Elop.
N Five months later, he writes a memo to his own staff.""", ['Elop', 'memo'], name='STEPHEN ELOP', look='elop', year='2010', prop='memo', tr='snap')
S('rig', """N It tells the story of a man on an oil platform in the sea, at night. He wakes up, and everything is on fire.
N Behind him, flames. Below him, black, freezing water. If he stays, he burns. So he jumps.
N Nokia, he wrote, is standing on a burning platform.~""", ['fire', 'flames', 'water', 'jumps', 'burning'], tr='push')
S('shop', """K Am I the man, or the platform?
A You are the platform.~""", foc='K')
S('stall', """N It was honest. It was also read by everybody who was about to buy a Nokia.
G I will take this one, please.
M Are you sure? Its own father says it is on fire.~""", ['honest', 'everybody'])
S('jump', """N Two days after the memo, Nokia jumped. It would drop Symbian, and move to Microsoft's Windows Phone.
N The trouble was that the new phones were months away. The old ones still had to be sold, with smoke coming out.""", ['jumped', 'Windows', 'months', 'smoke'])
S('appshop', """N The new phones, when they came, looked good. Great cameras. Bright colours. But it was a third shop, in a town with two.
N Programmers waited for customers. Customers waited for programs.
N It was a wedding where the guests are waiting for the food, and the cook is waiting for the guests.~""", ['good', 'third', 'waited', 'wedding'], n=0, tr='whip')
S('signpost', """N Should it have picked Android? It is the question every old Nokia fan still asks.
N Elop believed Nokia would struggle to stand out there. And look at who did choose Android. H T C faded. L G quit phones completely in twenty twenty-one.
N So Android was a road. It was never a guarantee.~""", ['Android', 'H', 'L', 'guarantee'])
S('deal', """N In September twenty thirteen, the king sold the crown. Microsoft would buy Nokia's phone business for about seven point two billion dollars.
N Around thirty-two thousand people moved with it.""", ['crown', 'seven', 'thirty-two'], tag='$7.2B', tr='push')
S('compare', """N Remember the number from the year two thousand? Roughly three hundred billion.~""", ['three'], l='2000: 300B EUR', r='2013: $7.2B', lo='bigcash', ro='smallcash', note='whole company / phone unit only')
S('shred', """N It did not work there either. In twenty fifteen, Microsoft wrote off about seven point six billion dollars on the deal. More than it had paid.
Y How do you lose more than you paid?
A Talent.~""", ['wrote', 'More'], tag='-$7.6B')
S('lightsout', """N BlackBerry's ending was quieter. It stopped designing its own phones in twenty sixteen. B B M closed in twenty nineteen.
N And on the fourth of January, twenty twenty-two, it switched off the services behind its classic phones.
N The little red light went out.^""", ['stopped', 'closed', 'switched', 'out'], tr='iris')
S('shop', """Y I felt that one.
K I know, my friend. I know.~""", dim=1)
S('nametag', """N Nokia's name went on one more trip. A company called H M D, started by former Nokia people, rented it from twenty sixteen.
N Its right to put that name on smartphones ran out in March twenty twenty-six. The simple button phones carry on, under an extended deal.""", ['rented', 'March', 'button'])
S('board', """A So. One company could not hear bad news.
A The other one could not give up good money.
K When you say it like that, it sounds simple.
A It looked simple from outside. It always does.^""", ['hear', 'money', 'simple'], notes=['COULD NOT HEAR|BAD NEWS', 'COULD NOT GIVE UP|GOOD MONEY', 'SIMPLE?'], tr='portal')

# ------------------------------------------------------------------------------------------------ 7
CH('A town with two landlords')
S('shop', """A All right. Suppose I bring you back. New phone. Strong body. Good camera.
K Torch.
A Torch. What would stop us?
N Five walls.~""", ['camera', 'walls'], blueprint=1, tr='snap')
S('towers', """N Wall number one. The town has two landlords. Nearly every smartphone on Earth runs on Google's Android, or on Apple's system.
N Bring a third system, and every bank, every taxi app and every chat app must build itself again, for you.
N Your bank is already struggling to keep two of them working.~""", ['landlords', 'Android', 'Apple', 'third'], tr='push')
S('clones', """N Fine, so you rent from Android. That is wall number two. Now you look like everyone else on the street.
N Same apps. Same shape. Same black rectangle. The customer turns it over and asks one question. How much?~""", ['two', 'Same', 'How'])
S('warehouse', """N Wall number three is size. In the third quarter of twenty twenty-six, Samsung and Apple together sold about forty-five of every hundred smartphones in the world.
N When you order parts for fifty million phones, the factory answers on the first ring.
N When you order for fifty thousand, you listen to music.~""", ['forty-five', 'first', 'music'], slabs=1)
S('memory', """N Wall number four is the timing. Artificial intelligence is eating the world's memory chips. Data centres buy them by the truck, so phone makers pay more.
N In that same quarter, world smartphone sales fell by about a fifth. The research firm I D C says it is the steepest drop it has ever recorded.
N The smaller brands were hit hardest. This is a terrible season to open a phone company.~""", ['eating', 'fifth', 'smaller'], tr='push')
S('strings', """N And wall number five is the one you can feel in your own hand.
N Your photos. Your watch. Your chats. Your bank cards. Your family group. Every one is a thin string, and the strings all tie to one phone.
N Changing your phone brand used to be like changing your shoes. Today it feels like moving house.""", ['photos', 'watch', 'chats', 'cards', 'family', 'moving'])
S('shop', """A But what if our phone is better?
N Better is not enough. It has to be better than moving house.
K But people love us. I have seen the comments.~""", foc='A')
S('shelf', """N They do. And love will sell one phone, for the shelf.
N An ecosystem sells the second phone, and the third, and the watch, and the storage. Every month.
Y Like a toll.
N Exactly like a toll.~""", ['love', 'ecosystem', 'toll'])
S('card', """N The toll never disappeared. It changed owners.~""", punch=4)
S('margin', """N There is one more reason they will not come back, and nobody expects it. They do not want to.
N Today, BlackBerry keeps about seventy-eight cents of every dollar it sells, before office costs. It is selling software. There is no glass to crack, and no warehouse of unsold phones.~""", ['want', 'seventy-eight', 'software'], tr='push')

# ------------------------------------------------------------------------------------------------ 8
CH('You used one today')
S('mast', """N So where did they go? Start with your last phone call.
N Your voice flew to a mast. Behind that mast sit machines that only a handful of companies on this planet can build at scale.
N One of them is Nokia.
K That is me?
A That is you.~""", ['mast', 'machines', 'Nokia'], tr='snap')
S('racks', """N And there is a new customer at the door. Artificial intelligence. Those giant data centres need to move oceans of data, and Nokia sells the equipment that moves it.
N From July to September twenty twenty-six, Nokia sold about five point one five billion euros of gear and services. Up ten percent in a year.
N Its sales to artificial intelligence and cloud customers more than doubled.""", ['customer', 'five', 'doubled'], tag='5.15B EUR', sub='JUL-SEP 2026', tr='push')
S('invest', """N In October twenty twenty-five, the chip giant Nvidia agreed to put a billion dollars into Nokia.
N Keep your feet on the ground, though. By the end of September, Nvidia had sold more than half of those shares. Analysts called it profit taking. And Nokia's share price has fallen by more than half from its recent high.""", ['billion', 'ground', 'sold', 'fallen'])
S('royalty', """N Then there is the rent. For decades, Nokia invented pieces of how phones talk to each other. Those ideas are patented.
N Apple pays for a licence. Samsung pays. Many others pay. In twenty twenty-four, that business brought in around two billion dollars.
K So other phones pay me rent?
A Many of them.
K Good morning to all my tenants.~""", ['rent', 'Apple', 'Samsung', 'two'])
S('car', """N Now, BlackBerry. In twenty ten, hunting for a way to save its phones, it bought a small Canadian software company called Q N X.
N It did not save the phones. It saved the company.~""", ['small', 'phones', 'saved'], tr='whip')
S('cardash', """N Q N X is an operating system for things that are not allowed to freeze.
N If your phone hangs, you sigh and restart it. If your car hangs on the expressway, nobody is sighing.
N That software is now inside more than two hundred and seventy-five million vehicles.~""", ['freeze', 'expressway', 'seventy-five'], tag='275,000,000+')
S('shop', """Y I am in cars?
A Two hundred and seventy-five million of them.
Y Do people know?
A No.
Y Do I at least blink?~""", foc='Y')
S('ledger', """N In the three months to August twenty twenty-six, BlackBerry brought in a hundred and sixty-three million dollars. Up twenty-six percent. It was the sixth profitable quarter in a row.
N It also sells secure communication to governments, the same promise it made in two thousand and one.
N But hold that next to the old toll. Eight hundred million a quarter, from fees alone. This company is healthy, and much, much smaller.""", ['hundred', 'sixth', 'governments', 'Eight'], tr='push')
S('compare', """N So both of them survived. And neither was saved by the thing that made it famous.
N Each one was saved by the boring thing sitting next to it.~""", ['survived', 'boring'], l='FAMOUS', r='BORING', lo='phones', ro='gear')

# ------------------------------------------------------------------------------------------------ 9
CH('So tell me straight')
S('shop', """K So tell me straight. Who killed us?""", foc='K', tr='snap')
S('verdict', """N Some of it was Apple and Google. They moved the fight from phones to shops, and they got there first.
N Some of it was inside the house. Nokia built a building where bad news could not climb the stairs. BlackBerry guarded its toll so well that it missed the train.
N And some of it was luck and timing, which nobody controls, and winners rarely mention.~""", ['Apple', 'inside', 'stairs', 'train', 'luck'], tr='push')
S('mirror', """N If you run anything, a shop, a team, a company, steal two questions from this story.
N Who around you is afraid to tell you the truth?
N And which toll are you protecting, while the train is boarding?~""", ['questions', 'afraid', 'toll'])
S('vote', """N Last one, and I want a proper argument. Could this happen to Apple?
N One side says yes, because it is guarding a very large toll of its own. The other side says never, because those strings are too strong.^""", ['yes', 'never'], q='COULD THIS HAPPEN TO APPLE?', a='YES. IT HAS|A TOLL TOO', b='NO. THE STRINGS|ARE TOO STRONG')
S('closing', """N It is late in Lagos. Ada pulls down the shutter. She does not put them back in the drawer.
N She leaves them in the window, where they can see the road.
N On the hill, a mast is blinking. Below it, a car goes by, and something small glows red on the dashboard.~""", ['shutter', 'window', 'mast', 'car'], tr='iris')
S('closing', """K Is it morning?
Y Go to sleep. You are working.^""", night=1)

# ================================================================================================ THE SHORT (9:16, own wording)
SHORT = []
def Z(scene, lines, w=(), **kw): SHORT.append(dict(scene=scene, lines=[l.strip() for l in lines.strip().split('\n')], w=list(w), kw=kw))
Z('duo', """K We were worth three hundred billion euros.
Y Eighty-three billion dollars. Who did this to us?""", a='K', b='Y', fx=960)
Z('stage', """N Everyone blames the iPhone. The truth is more embarrassing.""", ['iPhone'], slab=1, fx=960)
Z('floors', """N At Nokia, bad news was afraid to climb the stairs. A red report left the ground floor, and arrived at the top smiling.""", ['climb', 'ground', 'red', 'report', 'smiling'], mode='report', fx=960)
Z('cupboard', """N Reports say its engineers had a touchscreen phone three years before Apple.""", ['engineers', 'touchscreen', 'three'], fx=960)
Z('toll', """N BlackBerry had a different disease. It charged a toll on every message. About eight hundred million dollars, every three months.""", ['message', 'eight', 'every', 'months'], fx=960)
Z('train', """N So when someone said, open our chat app to every phone, it protected the toll. And WhatsApp took the passengers.""", ['open', 'every', 'protected', 'WhatsApp'], tag='$19B', fx=960)
Z('cardash', """N Today, neither makes a phone. But BlackBerry software sits inside two hundred and seventy-five million vehicles.""", ['neither', 'software', 'seventy-five'], tag='275,000,000+', fx=960)
Z('mast', """N And Nokia may have carried your last call.""", ['Nokia', 'carried', 'last'], fx=960)
Z('vote', """N So who was worse? The company that hid the bad news, or the one that loved its toll? Pick a side.~""", ['hid', 'loved'], q='WHO WAS WORSE?', a='NOKIA|HID THE NEWS', b='BLACKBERRY|LOVED THE TOLL', fx=960)

if __name__ == '__main__':
    n = sum(len(l.split()) - 1 for s in SHOTS for l in s['lines'] if l); print('shots', len(SHOTS), 'lines', sum(len(s['lines']) for s in SHOTS), 'words', n, 'est min', round(n / 143, 1))
    print(sorted({s['scene'] for s in SHOTS}), len({s['scene'] for s in SHOTS}))
