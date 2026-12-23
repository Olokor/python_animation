"""
THE SCRIPT.  TITLE: Why Stealing This 380 Million Dollar Machine Is Useless
Fingerprint 752643536: entry = an ending first (the robbery already worked); lens = the thieves; structure = a shopping list that keeps growing;
comparison worlds = a stencil and a torch, a grandmother's recipe, restaurants sharing an oven, a maze; cast = three cartoon thieves and the machine itself.

S(scene, lines, w=[event words], **options)
Each line is "WHO text".  N narrator, B the Boss, P Pip the new thief, V Vera who used to repair these machines, M the machine, T a drop of tin.
A line ending in ~ gets a longer breath, ^ a long hold.
w = words that trigger the things drawn in the scene, in order. Change wording freely, but keep the words listed in w.
"""
SHOTS = []
def S(scene, lines, w=(), **kw):
    SHOTS.append(dict(scene=scene, lines=[l.strip() for l in lines.strip().split('\n')], w=list(w), kw=kw))
def CH(title): S('chapter', '', title=title)

# ------------------------------------------------------------------------------------------------ COLD OPEN
S('hangar', """N Three thieves have just pulled off the biggest robbery in the world.""", ['Three', 'biggest'], proud=1, dark=1)
S('pricetag', """N The newest model of this machine costs about three hundred and eighty million dollars.""", ['eighty'], tr='whip')
S('elephants', """N It weighs as much as twenty-five elephants.""", ['weighs', 'elephants'], tr='push')
S('convoy', """N They moved it in two hundred and fifty crates. Nobody saw a thing.~""", ['crates'], tr='whip')
S('prints', """N Machines like this print the most advanced chips on Earth. The brains of new phones. The brains of artificial intelligence.""", ['chips', 'phones', 'artificial'], tr='push')
S('lever', """B Pip. Switch it on.
P Switching it on.~""", ['Switching'])
S('lever', """P Boss?
M No.~""", off=1)
S('card', """N The perfect robbery. Of a very large paperweight.~""", punch=3)
S('onepin', """N The thieves are cartoons. The machine is real. One company on Earth builds it, in one Dutch town, and nobody has managed to copy it.""", ['cartoons', 'real', 'Dutch', 'nobody'], tr='snap')
S('tried', """N People have tried. With stolen files. With false names. With a secret laboratory.~""", ['files', 'names', 'laboratory'], tr='push')
S('hangar', """V Boss, there is something strange in crate number one.
B Gold?
V A bucket.
M Please be careful with that.~""", ['bucket'], bucket=1, dark=1, tr='whip')
S('listpad', """N So what did they forget to steal? Read their shopping list with me. It starts with one line.~""", ['shopping', 'one'], items=[('1. THE MACHINE', 1, 'y', 1)], tr='push')

# ------------------------------------------------------------------------------------------------ 1
CH('You need how many people?')
S('hangar', """V I used to repair these. Sit down, both of you.
V You did not steal a machine. You stole a patient, and you left the hospital behind.""", ['patient', 'hospital'], tr='snap')
S('engineers', """N The newest model takes about two hundred and fifty engineers to put together. And about six months.~""", ['engineers', 'months'], tr='carry')
S('hangar', """P There are three of us.
V Then it will be ready in forty-two years.
B Cancel my weekend.~""", ['forty-two'], plates=['42 YEARS'])
S('remote', """N And there is a second problem. These machines need constant repairs and updates from the people who built them.
N In twenty twenty-four, Bloomberg reported that ASML can use that link to shut its top machines down from far away.~""", ['second', 'updates', 'Bloomberg', 'shut'], tr='push')
S('hangar', """M I would like to speak to the Netherlands.
P It is homesick.
M I am locked. It is different.~""", tr='whip')
S('stencil', """N So what does it do on a good day? Hold a stencil in front of a torch, and a picture lands on the wall.
N That is the whole idea. Now shrink the picture, until its lines are thousands of times thinner than a hair.""", ['stencil', 'torch', 'picture', 'shrink', 'hair'], tr='push')
S('rice', """N Ordinary light is too fat for that job. It is like signing your name on a grain of rice with a paintbrush.
N You need thinner light. Down here on Earth, nature does not hand it out. So you have to make it.~""", ['rice', 'paintbrush', 'thinner', 'make'], tr='whip')
S('listpad', """B Fine. Put the light on the list.~""", ['light'], items=[('1. THE MACHINE', None, 'y', None), ('2. THE LIGHT', 0, '', None)], foc=0)

# ------------------------------------------------------------------------------------------------ 2
CH('Fifty thousand tiny suns')
S('tin', """N This is a drop of tin. Melted. Thinner than a hair. It is flying through an empty chamber at two hundred and fifty kilometres an hour.
T Wheee!~""", ['tin', 'empty', 'fifty'], mode='fly', tr='snap')
S('tin', """N A laser taps it, and squashes it into a pancake.
T Oh. That was not so bad.
N Then comes the second laser.~""", ['laser', 'pancake', 'second'], mode='hit')
S('sunny', """N For an instant, that speck reaches about two hundred and twenty thousand degrees.
N That is more than thirty times hotter than the surface of the sun.~""", ['speck', 'degrees', 'thirty', 'sun'], tr='iris')
S('counter', """N And out comes one little flash of the light we wanted. One flash is useless. So the machine does it again.
N Fifty thousand times. Every second. Blink, and thousands of drops are gone.~""", ['flash', 'useless', 'Fifty', 'Blink'], tr='flood')
S('hangar', """B So we steal the laser.
V It weighs more than ten tonnes. It has four hundred and fifty thousand parts. A German company called Trumpf makes it.
B Pip, how is your back?~""", ['ten', 'fifty', 'Trumpf'], plates=['10+ TONNES', '450,000 PARTS', 'MADE BY TRUMPF'], tr='whip')
S('absorb', """N Say they get it. Now this light has a bad habit. It dies.
N Air swallows it. Glass swallows it. Every normal lens ever made is useless.""", ['dies', 'Air', 'Glass', 'lens'], tr='tear')
S('bounce', """N So the trip happens in a vacuum, with the air pumped out. And the light has to bounce. Mirror, to mirror, to mirror, down to the chip.~""", ['vacuum', 'Mirror', 'mirror', 'mirror', 'chip'], tr='whip')

# ------------------------------------------------------------------------------------------------ 3
CH('A mirror as wide as Nigeria')
S('nigeria', """N The largest of these mirrors is about a metre across. Now stretch one in your head, until it is as wide as Nigeria.
N All the way from Lagos to the hills of Cameroon. The bumps on it would be about as thick as one hair.~""", ['metre', 'stretch', 'Lagos', 'bumps', 'hair'], tr='snap')
S('town', """N They come from one company. Zeiss, in a German town of about eight thousand people.
N ASML says it has no second source. And that its own output is limited by how many Zeiss can make.~""", ['Zeiss', 'thousand', 'second', 'limited'], tr='push')
S('hangar', """B Then we rob the town.
V There are no spares, Boss. The whole world is in one queue.~""", ['queue'])
S('suppliers', """N And Zeiss is one name. In its last annual report, ASML counted five thousand one hundred suppliers.""", ['counted'], tr='carry')
S('band', """N Most of the parts come from outside. ASML keeps the hardest job for itself. It makes thousands of strangers play in time.~""", ['outside', 'hardest', 'time'], tr='push')
S('scroll', """P Boss? The list is now five thousand one hundred and two lines long.
B Use the back of the paper.~""", ['thousand'])
S('vote', """N Quick argument for the comments. Should one company hold this much of the world's future?
N One side says yes. It took the risk, so it earned the prize. The other side says no. That is too much power under one roof.^""", ['yes', 'no'], q='SHOULD ONE COMPANY HOLD THIS?', a='YES. IT TOOK|THE RISK', b='NO. TOO MUCH|POWER', tr='flip')

# ------------------------------------------------------------------------------------------------ 4
CH('Cook until it is ready')
S('kitchen', """N Suppose they get everything. Every part. Every drawing. It still fails, and your grandmother could tell you why.
N Ask for her jollof rice, and she will write it down. Rice. Tomatoes. Pepper. And then, one line that will ruin your life.""", ['grandmother', 'Rice', 'Tomatoes', 'Pepper', 'line'], tr='snap')
S('card', """N Cook until it is ready.~""", punch=3)
S('kitchen', """N How long is that? She cannot tell you. Her hands know.
N You follow the paper exactly. And you get charcoal.~""", ['hands', 'charcoal'], burnt=1)
S('splash', """N This machine is full of lines like that. Take the tin. It splashes. And a few nanometres of dirt can ruin the mirror beside it.
N Learning to keep that one mirror clean took years.""", ['splashes', 'dirt', 'years'], tr='flip')
S('hangar', """V None of that is in the drawings, Boss. It is in people.
P So where do you buy the years?
M Start with the bucket.~""", ['people'], tr='whip')

# ------------------------------------------------------------------------------------------------ 5
CH('What the bucket was for')
S('shed', """N Eindhoven, nineteen eighty-four. A shed beside a Philips office. The roof leaks.~""", ['Philips', 'leaks'], label='EINDHOVEN, 1984', tr='snap')
S('shed', """N This is where ASML starts. Forty-seven people from Philips, and a machine that moves on oil.
N A chip can be ruined by one speck of dust. And this thing sweats.""", ['Forty-seven', 'oil', 'dust', 'sweats'], baby=1)
S('shed', """N One early engineer, Martin van den Brink, remembered it smelling like an old car shop.
N Its pumps were so noisy that they ended up in a shipping container, outside.~""", ['car', 'container'], baby=1, pumps=1)
S('lot', """N Philips paid its share mostly in machines. Seventeen of them. They could not sell one.""", ['Seventeen', 'sell'], tr='push')
S('hangar', """M I was young.
V You were leaking.
M I was expressing myself.~""", tr='whip')
S('rope', """N By the early nineties, the money was almost gone. ASML begged Philips for thirty million guilders more.
N One board member, Henk Bodt, talked the others into it. One last time.~""", ['gone', 'thirty', 'Bodt', 'last'], tr='tear')
S('hall', """N Meanwhile, in Japan, a researcher named Hiroo Kinoshita had done something wild. He had made a picture with that thin, impossible light.
N He showed it to a room of scientists in nineteen eighty-six. They did not believe him.~""", ['Kinoshita', 'picture', 'room', 'believe'], tr='flip')
S('race', """N Turning that picture into a product took more than thirty years. Canon and Nikon, once the giants of this trade, fell away.
N ASML had a first prototype in two thousand and one. The first chips you could buy came in twenty nineteen.~""", ['thirty', 'Canon', 'Nikon', 'one', 'nineteen'], tr='push')
S('oven', """N And who paid for the wait? Picture three restaurants that hate each other, all putting money into the same oven.
N In twenty twelve, Intel, Samsung and TSMC did that. They bought almost a quarter of ASML, and promised one point three eight billion euros for research.""", ['three', 'oven', 'Intel', 'Samsung', 'TSMC', 'billion'], tr='whip')
S('card', """N You cannot steal a wet Tuesday in nineteen eighty-four.~""", punch=4)

# ------------------------------------------------------------------------------------------------ 6
CH('The ones who really tried')
S('court', """N Real people have tried to skip the queue. In California, a jury found that a company called Xtal had stolen ASML's secrets.
N The judgment was eight hundred and forty-five million dollars. Xtal was already bankrupt. ASML said it could not collect.""", ['stolen', 'eight', 'bankrupt'], tr='snap')
S('cell', """N In twenty twenty-five, a Dutch court gave a former ASML engineer three years in prison. He had shared chip files with a contact in Russia.""", ['three', 'files'], tr='iris')
S('hangar', """P Three years?
B Hold your bucket.~""")
S('lab', """N Then there is the big one. In December twenty twenty-five, Reuters reported on a secret laboratory in Shenzhen, in China.
N Former ASML engineers. Huge bonuses. False names on their identity cards. A camera over every desk.~""", ['Shenzhen', 'bonuses', 'False', 'camera'], tr='push')
S('proto', """N And a machine. It is much bigger than the original, and fills almost a whole factory floor.
N According to Reuters, it really makes the light. What it had not made was one working chip.~""", ['machine', 'bigger', 'light', 'chip'], tr='push')
S('bulbs', """N In October twenty twenty-six, a company in Shanghai claimed a light source of fifteen watts. Outsiders have not checked it.
N A commercial machine needs around five hundred.~""", ['fifteen', 'checked', 'five'], tr='whip')
S('maze', """N Now the strongest argument for the copycats. ASML had to find out if this was possible at all. Everyone after it already knows the answer is yes.""", ['find', 'yes'], tr='flip')
S('dates', """N The reported target for working chips is twenty twenty-eight. People close to the project call twenty thirty more realistic.
N Other experts doubt that it will happen in the next ten years.~""", ['twenty-eight', 'thirty', 'ten'])
S('vote', """N So be honest with me. If your country was locked out of this machine, would you want it to copy one?
N Is that catching up? Or is that stealing?^""", ['catching', 'stealing'], q='LOCKED OUT. WOULD YOU COPY IT?', a='YES. THAT IS|CATCHING UP', b='NO. THAT IS|STEALING', tr='flip')

# ------------------------------------------------------------------------------------------------ 7
CH('It will not hold still')
S('chase', """N Now the cruel part. Say a copy works tomorrow morning. It is a copy of yesterday.""", ['copy', 'yesterday'], tr='snap')
S('chase', """N In twenty twenty-five, ASML spent four point seven billion euros on research. That is close to nine thousand euros, every minute.~""", ['research', 'minute'], money=1)
S('queue', """N And the queue keeps growing. In October twenty twenty-six, ASML reported record sales of eleven point seven billion euros, in three months.
N It also said that it cannot build enough machines for everyone in twenty twenty-seven or twenty twenty-eight.~""", ['queue', 'record', 'enough'], tr='flood')
S('listpad', """N So look at the list one last time. The machine can be stolen. The files have been stolen. The people can be hired.
N The forty years cannot.~""", ['machine', 'files', 'people', 'forty'], items=[('THE MACHINE', None, 'y', 0), ('THE FILES', None, 'y', 1), ('THE PEOPLE', None, 'y', 2), ('THE FORTY YEARS', None, 'n', 3)], tr='push')
S('hangar', """P Boss. Can we take it back?
B Two hundred and fifty crates, Pip.
M I would like a window seat.~""", tr='push')
S('lastnight', """N Somewhere in Veldhoven tonight, somebody is fixing a problem that is not on any list yet.
N In a few years, the next thief will need that one too.~""", ['problem', 'thief'], label='VELDHOVEN, TONIGHT', tr='iris')
S('lastnight', """V Pip. You forgot your bucket.^""", ['bucket'], end=1)

# ================================================================================================ THE SHORT (9:16, own wording)
SHORT = []
def Z(scene, lines, w=(), **kw): SHORT.append(dict(scene=scene, lines=[l.strip() for l in lines.strip().split('\n')], w=list(w), kw=kw))
Z('pricetag', """N You could steal this tonight. It costs three hundred and eighty million dollars.""", ['eighty'])
Z('lever', """B Switch it on.
M No.""", off=1)
Z('remoteshort', """N Its maker can reportedly lock it from another country.""", ['lock'])
Z('tin', """N Inside, lasers blow up drops of melted tin. Fifty thousand of them, every second.""", ['lasers', 'drops', 'Fifty'], mode='hit')
Z('nigeria', """N Stretch one of its mirrors as wide as Nigeria, and the bumps would be as thick as a hair.""", ['mirrors', 'Stretch', 'Nigeria', 'bumps', 'hair'])
Z('proto', """N Reuters says a secret lab in China built its own. It made the light. At the time of that report, it had not made one working chip.""", ['lab', 'built', 'light', 'chip'])
Z('kitchen', """N Because the drawings are like your grandmother's recipe. The important part is in her hands.""", ['drawings', 'recipe', 'important', 'part', 'hands'])
Z('shed', """N And these hands took forty years. They started in a shed with a leaking roof.""", ['shed', 'leaking'], baby=1)
Z('vote', """N If your country was locked out, would you copy it? Is that catching up, or stealing? Pick a side.~""", ['catching', 'stealing'], q='WOULD YOU COPY IT?', a='YES. THAT IS|CATCHING UP', b='NO. THAT IS|STEALING')
