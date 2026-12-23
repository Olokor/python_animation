"""
short_scripts.py - every word of the seven shorts. Same rules as script.py:
S(scene, lines, w=[event words], ...)   N narrator, K Nokia-style phone, Y BlackBerry-style phone, A Ada, X glass phone, G and M extras.
~ = longer breath, ^ = long hold. Words in w= trigger the drawings: keep them in the line.  vw = how much of the set is visible (smaller = closer).
Every fact is from the long film (as of December 2026). Claims keep their "reports say".
"""
SHORTS = {}; _L = []
def new(n, title, top, cover, bg, mood, post, tags):
    global _L
    _L = []; SHORTS[n] = dict(title=title, top=top, cover=cover, bg=bg, mood=mood, post=post, tags=tags, shots=_L)
def S(scene, lines, w=(), **kw): _L.append(dict(scene=scene, lines=[l.strip() for l in lines.strip().split('\n')], w=list(w), kw=kw))

# ------------------------------------------------------------------------------------------------ 1
new(1, 'The Phone in the Nokia Cupboard', ('3 YEARS', 'BEFORE THE iPHONE?'), ('THEY HAD IT', 'IN 2004?', 'K'), ('#1f4f8f', '#3f86c9'), ('tense', 104),
    "Reports say Nokia's engineers had a working touchscreen phone three years before the iPhone. So why did nobody sell it? Researchers asked 76 people, and the answer was fear.\n\nWho is more to blame: A) the bosses who shouted, or B) the managers who kept quiet?", '#Nokia #TechHistory #Leadership #MindScope')
S('hero', "N Reports say Nokia had a touchscreen phone three years before the iPhone.", ['touchscreen', 'three'], who='K', mood='shock', pl=[('TOUCHSCREEN?', 100, '#f4d35e'), ('3 YEARS EARLIER', 92, '#ffffff')])
S('cupboard', """N Its own engineers had one working in two thousand and four. Three years early.
K I had a touchscreen?
A It was in a cupboard.~""", ['engineers', 'four', 'Three'], mv=1, vw=1100)
S('card', "N So why did nobody sell it?~", punch=3)
S('interview', "N Years later, researchers sat down with seventy-six people who knew Nokia from the inside. They kept hearing about one thing. Fear.~", ['researchers', 'seventy-six', 'Fear'], vw=1250)
S('floors', "N The bosses at the top were afraid of investors and rivals. The managers in the middle were afraid of the bosses.", ['investors', 'middle'], mode='fear', mv=1, vw=1500)
S('boardroom', "N One manager was told to challenge a bad decision. He said he did not have the courage. He had a family, and small children.~", ['challenge', 'courage', 'children'], mode='shout', vw=1200)
S('floors', """N So picture one report, climbing that building. On the ground floor, it says the software is falling behind.
N One floor up, it only has challenges. Next floor, it is improving. And at the top desk, the sun is shining.~""", ['climbing', 'falling', 'challenges', 'improving', 'shining'], mode='report', vw=1150, cx=1010)
S('topdesk', """G Wonderful news. Why does the paper smell of smoke?
M New ink, sir.~""", vw=1150)
S('dinner', "N You know this game. How is school? Fine. How was the exam? Fine. And then the results arrive.~", ['school', 'exam', 'results'], mv=1, vw=1250)
S('race', "N In two thousand and seven, Nokia had about half of the smartphone market. By early twenty eleven, it had about twenty-seven percent, and it was sliding.", ['half', 'twenty-seven', 'sliding'], a='NOKIA', b='TOUCH PHONES', who='K', lose=1, pa='51%', pb='27%', vw=1500)
S('card', "N Everybody knew. Nobody said it.~", punch=2)
S('vote', "N So who do you blame more? The bosses who shouted, or the managers who kept quiet?~", ['bosses', 'managers'], q='WHO IS|TO BLAME?', a='THE BOSSES|WHO SHOUTED', b='THE MANAGERS|WHO KEPT QUIET')
S('finale', "N The whole story is on MindScope. Bring popcorn.")

# ------------------------------------------------------------------------------------------------ 2
new(2, 'The 800 Million Dollar Fee That Trapped BlackBerry', ('$800 MILLION', 'EVERY 3 MONTHS'), ('$800M', 'WAS THE TRAP?', 'Y'), ('#3a1f5f', '#6b46a0'), ('mystery', 96),
    "In 2010 BlackBerry collected about 800 million dollars every three months from a fee, and more than 90 percent of it was profit. Then somebody suggested opening BBM to every phone, and that fee was in the way.\n\nWould you A) keep the sure money, or B) open BBM to everyone?", '#BlackBerry #BBM #Business #MindScope')
S('hero', "N In twenty ten, BlackBerry collected about eight hundred million dollars, every three months. Not from phones. From a fee.~", ['eight', 'phones'], who='Y', mood='proud', pl=[('$800 MILLION', 110, '#8fe0a0'), ('NOT FROM PHONES', 84, '#ffffff')])
S('toll', "N Every BlackBerry email passed through the company's own computers. And the phone networks paid for that. Every month. For every user. Imagine you build cars, and you also own the bridge. You sell the car once. You collect the toll forever.", ['computers', 'month', 'once', 'forever'], mv=1, vw=1300)
S('cashgate', "N Eight hundred million a quarter. And more than ninety percent of it was profit.~", ['eight', 'ninety'], tag='$800M', sub='EVERY 3 MONTHS', vw=1200)
S('chat', "N BlackBerry also owned a treasure. B B M. A chat app that sixty million people used every month. But it lived behind a wall. To get in, you had to buy the phone.", ['treasure', 'sixty', 'wall'], wall=1, mv=1, vw=1250)
S('pitch', "N Then an executive had a bold idea. Tear down the wall. Put B B M on every phone. iPhone. Android. All of them. One of the two bosses loved it, and he pitched it to a dozen big networks.", ['wall', 'iPhone', 'Android', 'loved', 'dozen'], vw=1300)
S('toll', "N But to win the networks over, BlackBerry had to cut its toll. Give up eight hundred million that is sure, for a maybe tomorrow. Would you sign that?~", ['cut', 'eight', 'sign'], mode='cut', mv=1, vw=1300)
S('exitdoor', "N In January twenty twelve, both bosses stepped down. The new one cancelled the plan. And Jim Balsillie left the board, and gave that as his reason.~", ['stepped', 'cancelled', 'Balsillie'], vw=1720)
S('train', "N B B M finally reached other phones in late twenty thirteen. Twenty million downloads in two weeks. But the party had already changed houses. Four months later, Facebook agreed to buy WhatsApp, for about nineteen billion dollars.~", ['finally', 'Twenty', 'changed', 'nineteen'], tag='$19B', mv=1, vw=1500)
S('shop', """Y Nineteen billion. For blue ticks.
K You had ticks.
Y I had ticks first.~""")
S('card', "N It saved the toll. It missed the train.~", punch=4)
S('vote', "N So, honestly. Would you keep the sure money, or open the app to everyone?~", ['keep', 'open'], q='WHAT WOULD|YOU DO?', a='KEEP THE|SURE MONEY', b='OPEN BBM|TO EVERYONE')
S('finale', "N The full story of both phones is on MindScope.")

# ------------------------------------------------------------------------------------------------ 3
new(3, 'The iPhone Killer That Came Back in Boxes', ('THE iPHONE', 'KILLER'), ('RETURNED?', '1 MILLION SOLD', 'Y'), ('#8f2430', '#d8563f'), ('tense', 110),
    "In 2007 Verizon asked BlackBerry's maker for an iPhone killer. It got the Storm. A million were sold in about two months, and reports say the vast majority had to be replaced.\n\nShould BlackBerry have A) kept its keyboard, or B) gone all glass in 2007?", '#BlackBerry #iPhone #TechHistory #MindScope')
S('hero', "N This phone was ordered to kill the iPhone. A million were sold. And then they started coming back.~", ['iPhone', 'million', 'back'], who='Y', mood='worry', pl=[('iPHONE KILLER', 100, '#ff8a7a'), ('1,000,000 SOLD', 92, '#8fe0a0'), ('RETURNED', 104, '#f4d35e')])
S('order', "N June two thousand and seven. Verizon, a giant American phone network, does not have the iPhone. So it asks BlackBerry's maker for an iPhone killer. With a touchscreen. And no keyboard.", ['Verizon', 'killer', 'touchscreen', 'keyboard'], who='VERIZON', what=['1 iPHONE KILLER', 'TOUCHSCREEN', 'NO KEYBOARD'], mv=1, vw=1300)
S('duo', """Y No keyboard? That is half of my face.
X Welcome to glass.~""", a='Y', b='X')
S('storm', """N Late in two thousand and eight, it arrives, months late. The BlackBerry Storm. Its whole screen is one giant button. You do not tap it. You pushed, until it clicked.
K So it was a doorbell.~""".replace('You pushed', 'You push').replace('it clicked', 'it clicks'), ['Storm', 'button', 'push', 'clicks'], mv=1, vw=1250)
S('returns', "N A million were sold in about two months. And then they started coming back. Reports say the vast majority had to be replaced. And according to a book on the company's fall, Verizon wanted around five hundred million dollars for the mess.~", ['million', 'back', 'replaced', 'five'], tag='$500M', vw=1300)
S('card', "N So Verizon went shopping again.~", punch=3)
S('race', "N This time, it pushed Android. In one year, Android went from about five percent of American smartphones to more than twenty-three. By late twenty eleven, it had forty-seven. BlackBerry had sixteen.", ['Android', 'twenty-three', 'sixteen'], a='BLACKBERRY', b='ANDROID', who='Y', lose=1, pa='16%', pb='47%', vw=1500)
S('kitchen', "N And nobody panicked, because the rest of the world was still buying BlackBerrys. It was a house with a fire in the kitchen, and a birthday party in the living room. Everyone you could see was dancing.~", ['fire', 'birthday', 'dancing'], mv=1, vw=1400)
S('unsold', "N In twenty thirteen, it launched a big new touchscreen phone. By September, it was writing off nine hundred and thirty-four million dollars, mostly unsold phones. Four thousand five hundred people were told to go.~", ['launched', 'nine', 'Four'], tag='-$934M', vw=1300)
S('card', "N It spent six years learning to be an iPhone. By then, everyone had one.~", punch=9)
S('vote', "N So what should it have done? Kept the keyboard and stayed small, or dropped it in two thousand and seven, and fought on glass?~", ['Kept', 'dropped'], q='BLACKBERRY|SHOULD HAVE...', a='KEPT THE|KEYBOARD', b='GONE GLASS|IN 2007')
S('finale', "N Who really killed BlackBerry? The answer is on MindScope.")

# ------------------------------------------------------------------------------------------------ 4
new(4, 'The Memo That Set Nokia on Fire', ('THE MEMO', 'THAT BURNED NOKIA'), ('WE ARE', 'ON FIRE!', 'K'), ('#c2410c', '#f59a2c'), ('tense', 108),
    "In 2011 Nokia's boss told his own staff that the company was standing on a burning platform. It was honest. It was also read by everybody who was about to buy a Nokia.\n\nWas the memo A) brave, or B) a disaster?", '#Nokia #Leadership #Business #MindScope')
S('hero', "N The boss of Nokia told his own staff that the company was on fire. And the whole world read it.~", ['fire', 'world'], who='K', mood='shock', burn=1, pl=[('ON FIRE', 130, '#ff8a3a'), ('EVERYBODY READ IT', 84, '#ffffff')])
S('figure', "N His name was Stephen Elop. He came from Microsoft, and five months into the job, he wrote a memo.", ['Elop', 'memo'], name='STEPHEN ELOP', look='elop', year='2011', prop='memo', mv=1, vw=1300)
S('rig', "N It is the story of a man on an oil platform, at night. He wakes up, and everything is on fire. Behind him, flames. Below him, freezing water. So he jumps. Nokia, he wrote, is standing on a burning platform.~", ['fire', 'flames', 'water', 'jumps', 'burning'], mv=1, vw=1200)
S('shop', """K Am I the man, or the platform?
A You are the platform.~""")
S('stall', """N It was honest. It was also read by everybody who was about to buy a Nokia.
G I will take this one, please.
M Are you sure? Its own father says it is on fire.~""", ['honest', 'everybody'], vw=1250)
S('jump', "N Two days later, Nokia jumped. It would drop its own software, and move to Microsoft's Windows Phone. But the new phones were months away. And the old ones still had to be sold, with smoke coming out.", ['jumped', 'Windows', 'months', 'smoke'], vw=1300)
S('appshop', "N When the new phones came, they looked good. But people buy a phone for its apps, and this was a third shop in a town with two. Programmers waited for customers. Customers waited for programs. A wedding where the guests wait for the cook, and the cook waits for the guests.~", ['good', 'third', 'waited', 'wedding'], n=0, mv=1, vw=1300)
S('deal', "N In September twenty thirteen, the king sold the crown. Microsoft would buy Nokia's phones for about seven point two billion dollars. About thirty-two thousand people moved with them.", ['crown', 'seven', 'thirty-two'], tag='$7.2B', vw=1300)
S('shred', """N Two years later, Microsoft wrote off about seven point six billion dollars on the deal. More than it had paid.
Y How do you lose more than you paid?
A Talent.~""", ['wrote', 'More'], tag='-$7.6B', mv=1, vw=1200)
S('card', "N He told the truth. The customers heard it too.~", punch=4)
S('vote', "N So what was that memo? Brave, because somebody finally said it? Or a disaster, because the buyers heard it first?~", ['Brave', 'disaster'], q='THAT MEMO|WAS...', a='BRAVE|HE SAID IT', b='A DISASTER|BUYERS RAN')
S('finale', "N See what Nokia does today. The full film is on MindScope.")

# ------------------------------------------------------------------------------------------------ 5
new(5, 'When Lagos Asked for Your BB Pin', ('DO YOU HAVE', 'A PIN?'), ("WHAT'S YOUR", 'PIN?', 'Y'), ('#c2256b', '#f2a03a'), ('warm', 106),
    "In 2012 the company said one out of every two smartphones in Nigeria was a BlackBerry. People stopped asking for your number. They asked for your pin.\n\nA) BBM or B) WhatsApp? And what was your BBM name?", '#BBM #BlackBerry #Nigeria #Throwback')
S('party', "N It was the cool phone. In Lagos, people stopped asking for your number. They asked for your pin.~", ['cool', 'number', 'pin'], vw=1250)
S('date', """G Hi. Can I have your number?
M Do you have a pin?
G I have a Nokia.
M Drive safely.~""", mv=1)
S('shop', """K That one hurt.
Y I enjoyed that decade.""")
S('chat', "N The pin was your address on BlackBerry Messenger. Chatting was free, when every text message cost money. And you could see that your message was delivered. Worse, you could see that it was read.~", ['Messenger', 'free', 'delivered', 'read'], mv=1, vw=1200)
S('redlight', "N A tiny red light would blink, and your thumb moved before your brain did.~", ['blink', 'thumb'], vw=1100)
S('pie', "N By twenty twelve, the company said that one out of every two smartphones in Nigeria was a BlackBerry. There was even a Nollywood film, BlackBerry Babes.", ['two', 'Nollywood'], frac=.5, title='SMARTPHONES IN NIGERIA, 2012', lab='BLACKBERRY', col='#5b3a78', extra='film', mv=1, vw=1400)
S('server', "N But every message went through the company's own machines. In October twenty eleven, they broke. One switch failed. Then its backup failed too. For about three days, tens of millions of people lost their messages.~", ['broke', 'switch', 'backup', 'three'], vw=1300)
S('shop', """A I remember that week. My boyfriend thought I was ignoring him.
Y Were you?
A On the second day, yes.~""")
S('train', "N And B B M only worked if you bought the phone. When it finally opened to everyone, in twenty thirteen, twenty million people downloaded it in two weeks. But the party had already changed houses. Facebook soon agreed to pay about nineteen billion dollars for WhatsApp.~", ['finally', 'twenty', 'changed', 'nineteen'], tag='$19B', mv=1, vw=1500)
S('lightsout', "N The company stopped designing its own phones in twenty sixteen. B B M closed in twenty nineteen. In January twenty twenty-two, it switched off the classic phones. And the little red light went out.^", ['stopped', 'closed', 'switched', 'out'], vw=1780, cx=960)
S('vote', "N So tell me. B B M, or WhatsApp? And what was your B B M name?~", ['M', 'WhatsApp'], q='BE HONEST', a='BBM|I MISS IT', b='WHATSAPP|MOVE ON')
S('finale', "N Find out who switched off that light. On MindScope.")

# ------------------------------------------------------------------------------------------------ 6
new(6, 'You May Have Used Nokia or BlackBerry Today', ('YOU USED ONE', 'TODAY?'), ('DEAD?', 'DID YOU USE US?', 'KY'), ('#0f766e', '#4fc3a1'), ('warm', 102),
    "Neither company makes a phone now, but both are alive and profitable. One helps carry phone calls. The other is inside more than 275 million vehicles.\n\nWho made the better comeback: A) Nokia or B) BlackBerry?", '#Nokia #BlackBerry #Technology #MindScope')
S('hero', "N You think these two are dead. There is a fair chance you used one of them today.~", ['dead', 'today'], who='KY', mood='calm', pl=[('DEAD?', 130, '#ff8a7a'), ('STILL ALIVE', 110, '#f4d35e')])
S('spot', """N Today, neither company makes a phone.
Y Excuse me?
K He means you.
N Both of you.~""", ['neither'], mv=1, vw=1150)
S('mast', """N But think about your last phone call. Your voice flew to a mast. Behind it sit machines that only a handful of companies can build at scale. One of them is Nokia.
K That is me?
A That is you.~""", ['mast', 'machines', 'Nokia'], vw=1200)
S('royalty', """N Nokia also invented pieces of how phones talk to each other. So other phone makers pay it for a licence. Apple pays. Samsung pays. In twenty twenty-four, that brought in around two billion dollars.
K So other phones pay me rent?
A Many of them.
K Good morning to all my tenants.~""", ['invented', 'Apple', 'Samsung', 'two'], mv=1, vw=1300)
S('car', "N And BlackBerry? In twenty ten, it bought a small software company called Q N X, to help save its phones. It did not save the phones. It saved the company.~", ['small', 'phones', 'saved'], mv=1, vw=1300)
S('cardash', "N Q N X runs things that are not allowed to freeze. If your phone hangs, you sigh. If your car hangs on the expressway, nobody is sighing. It is now inside more than two hundred and seventy-five million vehicles.~", ['freeze', 'expressway', 'seventy-five'], tag='275,000,000+', vw=1300)
S('shop', """Y I am in cars?
A Two hundred and seventy-five million of them.
Y Do I at least blink?~""")
S('compare', "N The famous thing did not save either of them. The boring thing sitting next to it did.~", ['famous', 'boring'], l='FAMOUS', r='BORING', lo='phones', ro='gear', mv=1, vw=1650, cx=960)
S('card', "N Look after your boring thing.~", punch=3)
S('vote', "N So who made the better comeback? Nokia, inside your phone calls? Or BlackBerry, inside your car?~", ['Nokia', 'BlackBerry'], q='BETTER|COMEBACK?', a='NOKIA|YOUR CALLS', b='BLACKBERRY|YOUR CAR')
S('finale', "N How did they lose the phones? That film is on MindScope.")

# ------------------------------------------------------------------------------------------------ 7
new(7, 'Why It Is So Hard to Start a Phone Company', ('5 WALLS NOBODY', 'CAN CLIMB'), ('BRING BACK', 'NOKIA?', 'K'), ('#1e3a8a', '#f08a3a'), ('epic', 100),
    "Strong body, good camera, a torch. So why can a great new phone brand not break in? Five walls: the two landlords, the clones, the size, the memory chips, and the strings on your own hand.\n\nCould this happen to Apple? A) Yes B) Never", '#Nokia #Smartphones #Business #MindScope')
S('shop', """A Suppose I bring you back. New phone. Strong body. Good camera.
K Torch.
A Torch. What could stop us?
N Five walls.~""", ['camera', 'walls'], blueprint=1)
S('towers', "N One. The town has two landlords. Nearly every smartphone runs on Google's Android, or on Apple's system. Bring a third one, and every bank and every chat app must build itself again, just for you.", ['landlords', 'Android', 'Apple', 'third'], mv=1, vw=1300)
S('clones', "N So you rent from Android. That is wall number two. Now you look like everyone else. Same apps. Same shape. And the customer asks one question. How much?~", ['two', 'Same', 'How'], vw=1300)
S('warehouse', "N Three. Size. Samsung and Apple sell about forty-five of every hundred smartphones in the world. Order parts for fifty million phones, and the factory answers on the first ring. Order for fifty thousand, and you listen to music.~", ['forty-five', 'first', 'music'], slabs=1, mv=1, vw=1400)
S('memory', "N Four. Bad timing. Artificial intelligence is eating the world's memory chips, so phone makers pay more. Last quarter, world phone sales fell by about a fifth. The smaller brands were hit hardest.~".replace('Last quarter,', 'From July to September,'), ['eating', 'fifth', 'smaller'], vw=1300)
S('strings', "N And number five is in your own hand. Your photos. Your watch. Your chats. Your bank cards. Your family group. Every one is a string, tied to one phone. Changing your phone brand now feels like moving house.", ['photos', 'watch', 'chats', 'cards', 'family', 'moving'], mv=1, vw=1400)
S('shop', """A But what if our phone is better?
N Better is not enough. It has to be better than moving house.
K But people love us. I have seen the comments.~""")
S('shelf', """N They do. Love will sell one phone, for the shelf. But the whole family of gadgets sells the second phone, and the watch, and the storage. Every month. Like a toll.
Y I know that toll.~""", ['love', 'gadgets', 'toll'], vw=1300)
S('card', "N The toll never disappeared. It changed owners.~", punch=4)
S('vote', "N So could the same thing happen to Apple? Yes, because it guards a toll of its own? Or never, because those strings are too strong?~", ['Yes', 'never'], q='COULD APPLE|FALL TOO?', a='YES. IT HAS|A TOLL TOO', b='NEVER|STRINGS WIN')
S('finale', "N How did two kings lose it all? The film is on MindScope.")
