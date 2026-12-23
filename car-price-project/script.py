"""
script.py - every word.  One row per line:  id SPEAKER text     N narrator, T teacher, R robot, S car seller.  "= title" starts a chapter.  ~ = a longer pause.
PARTS says where each part happens: stage = the car lot, note = the notebook, board = the chalkboard.
RULES: trouble first, then the picture, then a tiny sum, then the name. Every number comes from the real notebook (nb.json, numbers.json).
"""
SAY = {'ford.csv': 'ford dot c s v', 'A I': 'A.I.', 'scikit-learn': 'sigh kit learn', 'Colab': 'co lab', 'Ka plus': 'Kah plus', 'ElasticNet': 'elastic net'}
TEXT = """
a1 R Today, I'm buying my first car! I saved for years!
a2 S My friend! Look at this beauty. A twenty eighteen Focus. Only sixteen thousand, nine hundred and ninety five pounds!
a3 R Wow! And the blue one? It's a Focus too. And it's from the same year.
a4 S Ah. That one is ten thousand, two hundred and ninety five.
a5 R Same car. Same year. And the red one costs almost seven thousand pounds more. Why?
a6 S It's a special price. For special people!
a7 R I'm special?!
a8 T Robot. Put your wallet away.~
a9 T These two adverts are real. And in this video, you'll build a machine that looks at any car and tells you. Fair price, bargain, or rip off.
a10 N It learns from almost eighteen thousand real adverts. You type the code with us, one small step at a time. And you don't need to know anything about machine learning.
a11 R And my money?
a12 T Stays in your pocket, until the machine has seen both cars.~

= What Is A Fair Price?
b1 T So, how would your uncle check a price, without a computer?
b2 R He'd look at other cars. The same kind, the same age. And he'd see what people ask for them.
b3 T That's the whole trick! Look at many cars, and learn what a car like this one usually costs.
b4 T What we know about the car, those are the clues. How old is it? How far did it drive? How big is the engine?
b5 T And what we want to guess is the price.
b6 R Clues go in. A price comes out!
b7 N When a machine learns from examples to guess a number, we call it regression. That's all the word means.~

= Open The Notebook
c1 N Time to code. We use a notebook. You write a little code, you run it, and the answer appears right below. The easy way is Google Colab. It runs in your browser, and you install nothing. The link is in the description.
c2 N The first step opens our file. Pandas is a tool for tables. And read csv reads the file. We call the table, cars.
c3 R Nothing happened!
c4 T It did. The table is in the memory now. If you want to see it, you have to ask. Head shows you the first five rows.
c5 R Oh! One row is one car!
c6 T And one column is one fact about it. The model. The year. The price that the seller wants, in pounds. And the mileage, that's how many miles it drove.
c7 N How many cars do we have? Ask for the shape. Seventeen thousand, nine hundred and sixty five rows, and nine columns.
c8 R I visited eighteen thousand cars, and my feet don't hurt!~

= The Car From The Future
d1 T Never trust a file. Before you use it, look for things that can't be true. The easiest way is to ask for the smallest and the biggest number in every column.
d2 R The oldest car is from nineteen ninety six. And the newest is from... twenty sixty?!~
e1 R A car from the year twenty sixty! Does it fly?
e2 S For you, my friend, of course it flies! Small extra fee.
e3 T Somebody typed the wrong number. That's all.~
f1 T And there's more. The smallest engine is zero. A car with no engine!
f2 R That's not a car. That's a very heavy shopping trolley.
f3 N Let's count them. Fifty one cars have an engine of zero.
f4 T We can't know the real engine. But it's only fifty one cars, out of almost eighteen thousand. So we take them out.
f5 N We keep the cars with a year up to twenty twenty. We keep the engines bigger than zero. And then we drop the duplicates. That means the same advert, twice.
f6 R Why is that bad? Two is better than one!
f7 T Imagine that a question from your homework is also in your exam. You don't have to understand it. You just remember the answer.
f8 N After cleaning, we have seventeen thousand, seven hundred and fifty nine cars.~
g1 T One more strange thing. The most expensive car in the file is a Focus. Almost fifty five thousand pounds!
g2 R Impossible! Throw it out!
g3 T Careful. It has a much bigger engine than a normal Focus. Maybe it's a rare, special one. It's strange, but it isn't impossible.
g4 T So here's the rule. Impossible goes out. Strange stays in.~

= The Picture
h1 T When you look at a used car, you don't think, this is from twenty seventeen. You think, this car is three years old. So we make a new column. The age.
h2 N The newest cars in our file are from twenty twenty. So the age is twenty twenty, minus the year. And then we ask for a picture.
h3 N Every dot is one car. Further right means older. Higher up means more expensive. What do you see?
h4 R It's a slide! Old cars are cheap!
h5 T But look at the new cars, on the left. Some are cheap, and some cost a fortune. So the age isn't the whole story.~

= The Envelope
i1 T Before our machine learns anything, we prepare its final exam. We take one car out of five, and we hide it in an envelope.
i2 R Why?
i3 T Because a good student can answer new questions. Not only the ones from the homework.
i4 R And where are my two cars?
i5 T Both are in the envelope. So the machine will never see their prices. Until the end.~
i6 N In code, this is train test split. Test size says how many cars go into the envelope. And random state is the number of the shuffle. Use forty two, and you get the same cars as we do.
i7 N Fourteen thousand, two hundred and seven cars to learn from. And three thousand, five hundred and fifty two in the envelope.~

= The Lazy Dealer
j1 S You want to know the price of a car? Easy! Every car costs twelve thousand pounds!
j2 R This rusty one?
j3 S Twelve thousand!
j4 R And that fast one?
j5 S Twelve thousand! I'm a busy man.~
k1 T He's lazy. He says the average price, for every car. But he's useful. If our machine can't beat him, it has learned nothing.
k2 T So let's measure how wrong he is. This car costs nine thousand. He says twelve.
k3 R He's wrong by three thousand pounds!
k4 T And this one costs fourteen thousand.
k5 R Wrong by two thousand!
k6 T Three thousand and two thousand is five thousand. Shared by two cars...
k7 R Two thousand five hundred pounds! On every car!
k8 N That's our score for the whole video. On average, how many pounds are we wrong? Small is good.~
l1 N We write this exam only once. It cuts our learning cars into five piles. It learns from four piles, and tests itself on the last one. Then it swaps, until every pile was the test once. And the envelope stays closed.
l2 N Now we send the lazy dealer into the exam. His name in the code is Dummy Regressor. And he's wrong by three thousand, seven hundred and thirteen pounds.~
l3 R Three thousand seven hundred pounds! That's a whole holiday!
l4 T This is the Miss. She eats the money that you lose. The better we get, the thinner she gets.
l5 R She's enormous!~

= One Clue
m1 T Let's start with one clue. The age. These are the average prices. One year old, about seventeen thousand. Two years, thirteen thousand. Three years, twelve.
m2 T Now we want one simple rule. Start with the price of a new car. Then take away the same amount, for every year.
m3 N The machine found the best rule. Start at seventeen thousand. And take away one thousand five hundred, for every year.
m4 R Let me try! Two years old. Seventeen thousand, minus three thousand. Fourteen thousand pounds!
m5 R Four years old. Minus six thousand. Eleven thousand pounds!
m6 T Very good. And a car that's twelve years old?
m7 R Twelve times fifteen hundred is eighteen thousand. Seventeen, minus eighteen... Minus one thousand pounds?~
n1 S Please. Take this car. I'll pay you a thousand pounds!
n2 R I love machine learning!
n3 T That can't be right. We'll fix it soon. First, let's see how good the rule is.~
o1 N In the notebook, we make a model, and we call it line. Then we tell it to fit. Fit means, go and learn. And it prints the two numbers of our rule.
o2 N Now the exam. With only the age, we're wrong by two thousand, seven hundred and six pounds.~
o3 R I saved a thousand pounds! With one clue!
o4 T And you just learned simple linear regression. One clue, one straight line.~

= The Twins
p1 T What else could tell us the price?
p2 R The mileage! A car that drove a lot is tired. So it must be cheaper!
p3 N Two clues then. The age, and the mileage.
p4 R I'll type it! And run! Aaah! Red! Red everywhere! I broke the computer!
p5 T You broke nothing. Everybody gets red errors, every day. Here's the secret. Don't read all of it. Read the last line.
p6 R Mileage, not in index.
p7 T Look closely. You typed a big M. In the table, it's a small m. For Python, those are two different words.
p8 R One letter? Python is worse than my grandmother. Okay. Small m. Run!
p9 N Two thousand, six hundred and ninety five.
p10 R That's only eleven pounds better! Why?~
q1 T Think about it. What happens to the miles, when a car gets older?
q2 R They go up. Every year, it drives more.
q3 T So the old cars are also the cars with many miles. The two clues are like twins. They tell you almost the same story.
q4 N When you've heard the story from one twin, the other twin can't surprise you. A good clue is a clue that tells you something new.~

= Something New
r1 T So, take two cars with the same age. What could still be different?
r2 R One is tiny. And the other one is a monster!
r3 T So let's give the machine the size of the engine.
r4 N We put three clues in a list. The age, the mileage, and the engine. The same model, and the same exam. One thousand, nine hundred and fourteen.~
r5 R Almost eight hundred pounds better! The engine is a good clue!
r6 T Now every clue has its own price tag, like a bill in a restaurant. One year takes away twelve hundred pounds. A thousand miles take away seventy. And one litre of engine adds six thousand two hundred.
r7 T So write me a bill. The car is two years old. It drove twenty thousand miles. And it has a one litre engine.
r8 R The start is nine thousand three hundred. Two years, minus two thousand four hundred.
r9 R Twenty times seventy, minus one thousand four hundred. And one litre, plus six thousand two hundred.
r10 R Together, eleven thousand seven hundred pounds! I wrote a price tag!
r11 N This is multiple linear regression. Multiple just means, more than one clue.~

= What's In A Name?
s1 S This one is a small family car. And that one is a sports car. Same age, same miles!
s2 R So the same price?
s3 S Ha! Ha! Ha! No.~
t1 T The name of the car is a clue too. But a name is a word. And you can't multiply a word.
t2 R Then every name gets a number! Fiesta is one. Focus is two. Mustang is three!
t3 T So a Mustang is three Fiestas? And if you add a Fiesta and a Focus, you get a Mustang?
t4 R Can I try that?
t5 T No. We use switches. Every name gets its own switch. On is one, and off is zero.
t6 R My car is a Focus. So the Focus switch is one. And all the others are zero!~
t7 N Pandas does it for us. Get dummies turns every word into switches. The name, the fuel, and the gearbox. Then we join them to our table, and cut it again, with the same shuffle.
t8 R Zeros, zeros, and one single one. I can see the Focus!
t9 N We add the switches to our clues, and we ask the exam. One thousand, three hundred and eighty three pounds.~
t10 T And these are the price tags of the names, compared with a Fiesta. A Focus adds two thousand two hundred pounds. A Mustang adds nine thousand.
t11 R And the Ka plus takes away three thousand eight hundred. Poor little car.
t12 N In books, these switches are called one hot encoding. One is hot, and all the others are cold.~

= The Tea Trick
u1 T Do you remember the car that paid you a thousand pounds?
u2 R My favourite car!
u3 T Our rule takes away the same money, every year. But real cars don't do that. In the first years, they lose a lot. Later, they lose only a little.
u4 R Like hot tea! First it cools down fast. And then slowly!
u5 T Exactly! So our line has to bend. We take away money for every year. And then we give a little back. The age, times the age, times one hundred.
u6 T Start at eighteen thousand eight hundred. Take away two thousand five hundred for every year. Try a car that's five years old.
u7 R Five years, minus twelve thousand five hundred. Five times five is twenty five, so I give back two thousand five hundred. That's eight thousand eight hundred!
u8 T The real average is eight thousand, seven hundred and eighty six. You're wrong by fourteen pounds.
u9 R I'm a genius! And twelve years? Minus thirty thousand. Twelve times twelve is one hundred and forty four, so fourteen thousand four hundred back. Three thousand two hundred pounds!
u10 N So nobody pays you to take an old car any more. This is polynomial regression. It sounds scary. But it's just a clue, times itself.~
u11 N In the notebook, that's one line. Age two is age times age. And the exam says, one thousand, two hundred and eighty one.~
u12 R We lose only a third of what the lazy dealer loses!~

= The Robot Gets Greedy
v1 R I don't need your eighteen thousand cars. I visited two hundred cars myself! And I wrote everything down!
v2 S He was here for nine days. He licked the windows.
v3 R It's called data collection.~
w1 R And I had a brilliant idea. I mix all my clues. The age times the miles. The engine times the age times the age. So five clues became fifty five!
w2 N Here's the robot's experiment. This cell is long, so pause if you need to. Mix multiplies the clues with each other, up to three at a time. Mine are his two hundred cars. And miss counts how many pounds he's wrong.
w3 R On my two hundred cars, I'm wrong by only one thousand, one hundred and sixty five! The best score ever!
w4 T And on cars that you never saw?
w5 N We have fourteen thousand of those. Let's ask him. Seven thousand, six hundred and nine!~
x1b S Ha! The robot is worse than me! Twelve thousand, my friend. Always twelve thousand!~
y1 T So, what happened?
y2 R I knew my two hundred cars by heart. Every scratch. But I didn't understand cars.
y3 T Like a student who learns the old exam by heart. Perfect on the old questions, and lost on the new ones.
y4 N This is called overfitting. The machine memorised, and it didn't learn.~

= Make Memorising Expensive
aa1 T How do you stop somebody from memorising?
aa2 R Take away his brain?
aa3 T Nicer than that. We charge him a fee. Every big price tag in his model costs extra. So he only uses a big number when it really helps.
aa4 T The first fee is called Ridge. It's the number, times itself. A tag of two costs four. A tag of one hundred costs ten thousand.
aa5 R So wild numbers are terribly expensive. And small numbers are almost free!
aa6 T The second fee is called Lasso. It charges the number itself. So even a tiny useless clue has to pay rent. And if it can't pay, it's thrown out.
aa7 R Out! And don't come back!
aa8 N And if you use both fees together, it's called Elastic Net.~
bb1 N Let's test all three. The same robot, the same two hundred cars. And again, cars that he never saw. Ridge, one thousand, seven hundred and thirteen. Lasso, one thousand, seven hundred and thirty four. And Elastic Net, one thousand, seven hundred and fourteen.
bb2 R From seven thousand six hundred, down to one thousand seven hundred! With the same cars!~
cc1 N And look at Lasso. The robot had fifty five clues. Lasso threw out thirty nine, and kept sixteen. And it's just as good.
cc2 T One question is left. How big should the fee be? With a tiny fee, he memorises again. With a huge fee, he's too scared to learn anything.
cc3 R So somewhere in the middle!
cc4 T Yes. And you never guess it. You try a few, and you keep the best.~

= The Best Trick Of All
dd1 T But there's something stronger than every clever trick. What would help the robot the most?
dd2 R More... cars?
dd3 T More cars!~
ee1 N So we go back to all fourteen thousand cars. We use all our clues, with the switches. And we mix every clue with every other clue, two at a time, with a Ridge fee. One thousand and seventy eight pounds!~
ee2 R Look at her! She's so thin!
ee3 T Two hundred cars, you can learn by heart. Fourteen thousand cars, you can't. You have to understand them.
ee4 N Remember that. A fee helps. But more good examples help even more.~

= Open The Envelope
ff1 R It's time! Can I open it?
ff2 T First, tell me why it was closed.
ff3 R Because we tried many models, and we picked the best one. So maybe we were a little lucky.
ff4 T Perfect. In this envelope, there are three thousand, five hundred and fifty two cars that our machine has never seen. Open it.~
gg1 N The machine guesses every hidden car. And on average, it's wrong by one thousand and thirty two pounds.
gg2 R It works! It really works!~
hh1 T Here are all the hidden cars. Further right is the real price. Higher up is our guess. On the line, the guess is perfect.
hh2 R They're almost all on the line!
hh3 N The lazy dealer loses three thousand, six hundred and sixty eight pounds on these cars. We lose one thousand and thirty two.
hh4 T There's one more score, called R squared. Zero is as bad as the lazy dealer. One is perfect. We got zero point nine one.~

= The Red Car And The Blue Car
jj1 R Mister seller! I'm back! And I brought a friend.
jj2 S A laptop?
jj3 R A judge.~
kk1 N We give the machine both cars. The age, the miles, the engine. But not the price. Then we put the fair price next to the real one.
kk2 N The red car. The seller wants sixteen thousand, nine hundred and ninety five. The machine says, thirteen thousand, five hundred and nine.
kk3 R Three thousand five hundred pounds too much! Rip off!
kk4 N And the blue car. The seller wants ten thousand, two hundred and ninety five. The machine says, twelve thousand, nine hundred and eighty eight.
kk5 R It's a bargain! I'll take it!~
ll1 T Wait. Why is it so cheap?
ll2 R Because he's a nice man?
ll3 T Robot. What does our machine not know?
ll4 R It never saw the car. It doesn't know about scratches. Or an accident. Or... what's that smell?
ll5 S That's not a smell. That's history.~
mm1 T So the machine doesn't say, buy this car. It says, look closer. The red one may have expensive extras. And the blue one may have a secret.
mm2 N That's what a good model does. It doesn't replace your brain. It shows your brain where to look.~

= Be Honest
nn1 N A good project also shows its worst mistake. Here it is. A small Focus, for twenty five thousand, nine hundred and ninety eight pounds. Our machine said thirteen thousand, seven hundred and eight.
nn2 T Maybe it's a special car. Maybe somebody typed the wrong price. We don't know. And it's fine to say that.
nn3 N Last step. We save the machine in a file. Tomorrow, you can open it, and it still knows everything.~
oo1 T And be careful. These adverts are from around twenty twenty. Since then, car prices have changed. So for a car today, you need adverts from today.
oo2 R A model gets old. Like milk.
oo3 T Like milk.~

= Your Turn
pp1 T Quick test! Answer before the robot does. A car in your file was built in the year twenty sixty.
pp2 R Impossible! Out!
pp3 T You add a new clue, and the score doesn't move.
pp4 R It's a twin! It told me nothing new!
pp5 T Great on your own cars, and terrible on new ones.
pp6 R Memorised! Charge a fee! Or bring more cars!
pp7 T A car is much cheaper than the machine says.
pp8 R Look closer. And smell it.~
qq1 N Now your homework. On the same page, you'll find files for other car makers. Change one word in the first step, and run the whole notebook again. How many pounds is your machine wrong? Write it in the comments.~
rr1 S So, my friend. You take the blue one?
rr2 R First, three questions. Did it have an accident? Can my mechanic look at it? And can we open the windows?
rr3 S In twenty years, nobody ever asked me that.
rr4 N Would you buy the blue car? Tell us why, or why not.
rr5 T I'm proud of you, robot.
rr6 R Teacher? Am I conscious yet?
rr7 T You didn't believe a price. That's a good start.~~
"""
PARTS = dict(a1='stage', b1='board', c1='note', e1='stage', f1='note', g1='board', h1='note', i1='board', i6='note', j1='stage', k1='board', l1='note', l3='board', n1='stage', o1='note', o3='board', p3='note', q1='board', r4='note', r5='board', s1='stage', t1='board', t7='note', t10='board', u11='note', u12='board', v1='stage', w1='board', w2='note', x1b='stage', y1='board', bb1='note', cc1='board', ee1='note', ee2='board', gg1='note', hh1='board', jj1='stage', kk1='note', ll1='stage', mm1='board', nn1='note', oo1='board', pp1='board', rr1='stage')
PARTS['p1'] = PARTS['r1'] = PARTS['u1'] = PARTS['aa1'] = PARTS['dd1'] = PARTS['ff1'] = 'board'
# ---------------------------------------------------------------- the shorts: each one is a small story. x lines = the car lot, then the board, z lines = back at the car lot
MORE = 'We build the whole machine, with real data, in the full video on The Code Artist!'
SHORTS = {
 1: dict(title='Same Car Same Year 6700 Pounds More', head='RIP OFF?', start="""
x1 R Same car. Same year. But this one costs six thousand, seven hundred pounds more!
x2 S It's a special price. For special people!
x3 T These are two real adverts. So how do you find out if somebody is cheating you?""", use='b1 b2 b3 b4 b5 b6', swap={'b1': "Think of your uncle. How would he check a price, without a computer?"}, board="""
y1 T So a machine looked at fourteen thousand other cars. And it learned what a car like this one usually costs.
y2 N For the red car, it says about thirteen thousand five hundred. The seller wants seventeen thousand.""", end="""
z1 R Three thousand five hundred pounds too much! I'm not that special.
z2 T Learning from old examples, to guess a number. That's called regression. """ + MORE),
 2: dict(title='This Car Pays You To Take It', head='MINUS 1,000 POUNDS', start="""
x1 S Please, take this car. I'll pay you a thousand pounds!
x2 R My A I says that's the right price!
x3 T Your A I only knows straight lines. Let's look at what it did.""", use='m6 m7 u3 u4 u5 u6 u7 u8', swap={'m6': "Its rule is simple. A new car costs seventeen thousand. And every year takes away fifteen hundred. So, a car that's twelve years old?", 'm7': "Twelve times fifteen hundred is eighteen thousand. Seventeen, minus eighteen. Minus one thousand pounds!",
   'u6': "Here's the new rule. Start at eighteen thousand eight hundred. Take away two thousand five hundred a year. Try five years."}, board='', end="""
z1 S So... you don't want the car?
z2 R Not for minus one thousand.
z3 T A clue, times itself, makes a line bend. That's polynomial regression. """ + MORE),
 3: dict(title='Why My Best Clue Was Worth Only 11 Pounds', head='THE USELESS CLUE', start="""
x1 R I gave my A I a brilliant new clue. And it got better by... eleven pounds!
x2 S Eleven pounds? That's a sandwich.
x3 T The A I guesses the price of a used car. It already knew the age. So the robot added the miles. How far did the car drive?""", use='q1 q2 q3 q4 r1 r2', swap={'q1': "That sounds smart. But think. What happens to the miles, when a car gets older?"}, board="""
y1 T So give it a clue that isn't a twin. The size of the engine.
y2 N And now it's almost eight hundred pounds better. With one clue!""", end="""
z1 R So I don't need more clues. I need new ones!
z2 T Exactly. Don't ask, is this clue true? Ask, does it tell me something new? """ + MORE),
 4: dict(title='My AI Was Perfect Until It Saw A New Car', head='IT JUST MEMORISED', start="""
x1 R I'm the best car expert in the world! I visited two hundred cars, and I know every price!
x2 S Okay, expert. How much is this one?
x3 R Er... eight thousand? No. Fifty thousand? I never saw this one!""", use='y1 y2 y3', swap={'y1': "So, what went wrong, robot?", 'y2': "I knew my two hundred cars by heart. On those, I was wrong by only eleven hundred pounds. On new cars, by more than seven thousand!"}, board="""
y5 T And there are two ways to fix it. The first one. Make it expensive to memorise. Every wild number in his rule costs a fee. So he keeps his rule simple.
y6 N With the fee, he's wrong by only seventeen hundred pounds. On cars that he never saw.
y7 T And the second way is even better. Show him more cars. You can learn two hundred cars by heart. But not fourteen thousand.""", end="""
z1 R So I didn't need a better memory. I needed to understand!
z2 T When a machine memorises, and doesn't learn, it's called overfitting. """ + MORE),
 5: dict(title='The Car From The Year 2060', head='NEVER TRUST A FILE', start="""
x1 R This car is from the year twenty sixty! Does it fly?
x2 S For you, my friend? Of course it flies!
x3 T It's a real line, from a real file with eighteen thousand cars. If your A I learns from that, it learns nonsense.""", use='', swap={}, board="""
y1 T So before you teach a machine, hunt for mistakes. And it's easy. Look at the smallest, and the biggest number in every column.
y2 R The biggest year is twenty sixty. That can't be true.
y3 R And the smallest engine is zero! A car with no engine!
y4 T Both are impossible. So they go out. Now this one. A Focus, for almost fifty five thousand pounds.
y5 R Out!
y6 T Wait. It has a very big engine. Maybe it's a rare one. It's strange, but it's possible. So it stays.""", end="""
z1 R Impossible goes out. Strange stays in.
z2 S And the flying one?
z3 T Out! That's called cleaning your data. """ + MORE),
 6: dict(title='The Bargain My AI Was Suspicious About', head='TOO CHEAP?', start="""
x1 R My A I says this car is worth thirteen thousand pounds. And he wants only ten thousand! I'll take it!
x2 T Stop! Why is it so cheap?
x3 S Because I like him!""", use='', swap={}, board="""
y1 T Let's look at what the A I knows. The age. The miles. The engine. And the name of the car.
y2 R That's a lot!
y3 T And now, what doesn't it know?
y4 R It never saw the car. It doesn't know about scratches. Or about an accident.
y5 T So there are two reasons for a low price. It's a real bargain. Or it has a problem that isn't in the data.""", end="""
z1 R Was it in an accident? Can my mechanic look at it? And what is that smell?
z2 S That's not a smell. That's history.
z3 T An A I doesn't tell you what to buy. It tells you where to look. Would you buy it? """ + MORE),
}
WHO = dict(N='NAR', T='TEACHER', R='MODEL', S='SELLER')
def spoken(t):
    for a, b in SAY.items(): t = t.replace(a, b)
    return t
def rows(text, extra=.32):
    out, n = [], 0
    for raw in text.strip().split('\n'):
        raw = raw.strip()
        if not raw: continue
        if raw[0] == '=': n += 1; out.append(('ch%d' % n, 'CARD', raw[2:], None, 0)); continue
        i, w, t = raw.split(' ', 2); gap = extra                      # a little silence after every line, so it can sink in
        while t.endswith('~'): t = t[:-1]; gap += .55
        out.append((i, WHO[w], t, spoken(t) if spoken(t) != t else None, gap))
    return out
def lines(): return rows(TEXT)
def short(n):
    s = SHORTS[n]; by = {r[0]: r for r in rows(TEXT, .25)}; mid = []
    for i in s['use'].split(): r = by[i]; t = s.get('swap', {}).get(i, r[2]); mid.append((i, r[1], t, spoken(t) if spoken(t) != t else None, min(r[4], .5)))
    ren = lambda L: [('q' + r[0],) + r[1:] for r in L]                      # board lines of a short: qy1, qy2 ...
    L = rows(s['start'], .22) + mid + ren(rows(s.get('board', ''), .25)) + rows(s['end'], .25); L[-1] = L[-1][:4] + (1.0,); return L
