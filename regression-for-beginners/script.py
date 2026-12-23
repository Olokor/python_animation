"""
script.py - every word of the lesson.  One row per line:  id SPEAKER text     N = narrator, T = teacher, R = robot.  "= title" starts a chapter.
~ at the end = a longer pause. The shorts use these same rows, so a fix here fixes both. Words used as cues live in pages.py.
HOW THE TEACHING WORKS: picture first, then a small sum, then the name of the thing. No letter or formula before its meaning is clear.
"""
SAY = {'scikit-learn': 'sigh kit learn', 'LassoCV': 'lasso C V', 'A I': 'A.I.'}
TEXT = """
h1 R I can guess the rent of a flat I have never seen!
h2 T Wonderful. How does it work?
h3 R No idea. I just press the button.~
h4 T Then today we open the box. You don't need any maths background. If you can add and multiply, you can follow all of this.
h5 N You'll meet six models. Simple, multiple and polynomial regression learn a pattern. Ridge, Lasso and Elastic Net keep that pattern under control. Don't worry about the names. Each one is a small step from the one before.~

= A Line That Guesses
a1 T You're looking for a flat. So you ask three neighbours what they pay. One room, two hundred dollars. Two rooms, four hundred. Three rooms, five hundred.
a2 R But I want four rooms. Nobody here has four rooms!
a3 T So you have to guess. Let's put the neighbours on a chart. Further right means more rooms. Higher up means more rent.
a4 R The dots climb, like stairs.
a5 T Good eye. So draw one straight line through them, and keep going. Now read the line at four rooms.
a6 R About six hundred and seventy dollars!
a7 N That is regression. The word sounds scary, but it only means this. Use the examples you have, to guess a number you don't have.~
a8 T Now, how do you describe a line to a computer? You only need two numbers. The first is the start. That's the height where the line begins, before you add any rooms.
a9 T The second is the step. That's how much the rent goes up when you add one room.
a10 R So my guess is the start, plus one step for every room?
a11 T Exactly. In our line, the start is sixty seven, and every step is one hundred and fifty. So what do you guess for four rooms?
a12 R Sixty seven to start. Then four steps of one hundred and fifty. Six hundred and sixty seven! The same as on the chart!
a13 N In books, the step is called the weight, and the start is called the bias. Same things, fancier names.~

= How the Machine Learns
b1 T But where did those two numbers come from? Nobody gave them to the machine. So it does what you would do. It tries something, and checks how wrong it was.
b2 T First try. Start at one hundred, with steps of one hundred. Now compare your guesses with the real rents.
b3 R One room. I guess two hundred. The real rent is two hundred. Perfect!
b4 R Two rooms. I guess three hundred, but it's really four hundred. I missed by one hundred.
b5 R Three rooms. I guess four hundred, but it's really five hundred. I missed by one hundred again.
b6 T Add up your misses.
b7 R Two hundred. Is that bad?
b8 T It's a score, like in golf. Lower is better. So let's beat it. Your guesses were too low, so take bigger steps. One hundred and fifty.
b9 R Now I guess two hundred and fifty, four hundred, and five hundred and fifty. I miss by fifty, zero, and fifty.
b10 T So the total is?
b11 R One hundred! It was two hundred before. I'm getting better!
b12 T You are. But look. Now the line is too high at both ends. So keep the steps, and lower the start, from one hundred to sixty seven.
b13 R I miss by seventeen, thirty three, and seventeen. That's sixty seven in total. My best score!~
b14 T One small detail. The machine multiplies each miss by itself before it adds them up. So a miss of two counts as four. But a miss of ten counts as one hundred.
b15 R So one big mistake is much worse than a few small ones.
b16 N Right. And that's all learning is. Guess. Measure the miss. Change the numbers a little. Keep what helps. The machine repeats this until nothing helps any more.~
b17 N In Python, it's only a few lines. Here are the rooms. Here are the rents. Then we make a model, and tell it to fit. Fit means, go and learn. It prints the step, one hundred and fifty, and the start, about sixty seven. Then we ask about four rooms.
b18 R Six hundred and sixty seven dollars. For a flat nobody told me about!
b19 N One clue, and one straight line. That's called simple linear regression.~

= Is It Any Good?
c1 R My line misses by sixty seven dollars in total. Is that good?
c2 T Compare it with somebody lazy. Somebody who never looks at the rooms. Whatever you ask, they say the average rent.
c3 R One room? Three hundred and sixty seven. A castle? Three hundred and sixty seven.
c4 N The lazy guesser misses by three hundred and thirty three in total. Our line misses by sixty seven. So looking at the rooms removed most of the mistake.
c5 T People turn this comparison into one score, called R squared. One means perfect. Zero means you're no better than the lazy guesser. Our line gets zero point nine six.
c6 R Almost one! That goes on my fridge.~
c7 T One warning. Always look at your data first. Imagine a fourth neighbour. Three rooms, but the rent is two thousand, because the taps are made of gold.
c8 R My line jumped! Now it thinks every big flat has gold taps!
c9 N Remember, the machine hates one big miss more than many small ones. So it moves the whole line, just to please one strange flat. A point like that is called an outlier. If it's a typing mistake, fix it. If it's real, ask yourself if it belongs with the others.~

= More Than One Clue
d1 R I have a problem. Two flats, both with four rooms. One costs seven hundred, and the other costs one thousand. My line can't explain that!
d2 T Because rooms are not the only thing that matters. One flat is close to the city centre. The other is far away.
d3 T So we give the machine two clues. The rooms, and the distance. And every clue gets its own price tag.
d4 N Think of a restaurant bill. Every item has a price. You multiply the price by how many you had, and then you add it all up. This model does the same thing.~
d5 T Here's what the machine learned. Every flat starts at three hundred. Every room adds two hundred. And every kilometre from the centre takes away fifty.
d6 R Takes away? So the price tag is minus fifty?
d7 T Yes. A minus only means this. More kilometres, less rent. Living far away is cheaper.
d8 T Now you write the bill. Four rooms, and eight kilometres from the centre.
d9 R Four rooms, at two hundred each. Eight hundred.
d10 R Eight kilometres, at minus fifty each. Minus four hundred.
d11 R Three hundred, plus eight hundred, minus four hundred. Seven hundred dollars!
d12 T And the other flat? Four rooms as well, but only two kilometres away.
d13 R This time I only lose one hundred. So it costs one thousand dollars. Mystery solved!~
d14 N This is multiple linear regression. Multiple just means more than one clue. Ten clues, ten price tags. And the machine finds them the same way as before. Guess, measure the miss, and adjust.
d15 T Careful with one thing. A price tag tells you what happens when you change one clue, and keep the others the same. One more room, at the same distance, is two hundred more.~
d16 N In Python, one thing changes. Every flat now has two numbers, the rooms and the distance. The machine prints two price tags, and the start. And for four rooms at eight kilometres, it says seven hundred.~

= When a Line Can't Bend
f1 T Not everything climbs in a straight line. Robot, let's measure your focus, from zero to five. You've had no coffee yet.
f2 R One out of five. What is a word?
f3 T Two cups.
f4 R Five out of five! I can see through time!
f5 T And four cups?
f6 R One out of five. I can hear colours. Who is shaking the room?~
g1 T Let's put you on a chart. No coffee, one. One cup, four. Two cups, five. Three cups, four again. Four cups, back down to one.
g2 R It goes up, and then down. Like a hill.
g3 T Now try to draw a straight line through a hill.
g4 R The best I can do is flat. It says coffee does nothing!
g5 T The line isn't stupid. It just can't bend. So we need two forces. One that lifts you up, and one that pulls you back down later.
g6 T The lift is easy. Every cup gives you four points. For the pull, here's the trick. Take the cups, and multiply them by themselves. One times one is one. Two times two is four. Three times three is nine. Four times four is sixteen.
g7 R It starts tiny, and then it gets huge!
g8 T And that's exactly what we want from a pull. Weak at first, strong later. So your focus starts at one, we add the lift, and we take away the pull.~
g9 R One cup. One, plus four, minus one. Four!
g10 R Two cups. One, plus eight, minus four. Five!
g11 R Three cups. One, plus twelve, minus nine. Four!
g12 R Four cups. One, plus sixteen, minus sixteen. Back to one. The coffee took back everything it gave me!~
g13 N So at first the lift wins, and the curve goes up. Later the pull wins, and the curve comes down. That's how you build a bend.
g14 N This is called polynomial regression. It's a big name for a small trick. Take a clue you already have, multiply it by itself, and use the answer as an extra clue.~
g15 N In Python, polynomial features makes that extra clue for us. The two means, go up to cups times cups. After that, it's the same model as before. And for three cups, it says four.~

= Memorising Is Not Learning
i1 R If one bend is good, then more bends must be better! Give me the bendiest curve you have!
i2 T All right. Here are ten people. They told us how much coffee they had, and how focused they were. And here's your bendy curve.
i3 R It touches every single dot! Zero mistakes! I'm a genius!
i4 T And here's the simple curve, with only one bend.
i5 R It misses nearly everybody by a little bit. Loser.~
i6 T Then let's ask both of them something new. Somebody drinks four cups. How focused are they? Remember, the scale goes from zero to five.
i7 R The simple curve says about one. And mine says... minus ten.
i8 T Minus ten. Out of five.
i9 R I would like to be retrained, please.~
i10 N What went wrong? Picture two students before an exam. The first one understands the lesson. The second one memorises the answers from last year. On last year's questions, the second student is perfect. But then the questions change.
i11 R And the second student cries.
i12 N Your bendy curve is the second student. It didn't learn how coffee works. It memorised ten people. This is called overfitting.~
i13 T So never judge a model on the examples it learned from. Hide some examples, and test it on those. Here are thirty new people.
i14 R On average, the simple curve misses by zero point four. The bendy one misses by one point four. That's more than three times worse!
i15 T Perfect on the old questions. Terrible on the new ones. That's how you catch it.~

= Ridge: A Fee for Big Numbers
j1 T So how do we stop a curve from going wild? Let's look inside. These are the numbers each curve uses.
j2 R The simple curve uses about four, and minus one. Nice and small.
j3 R And mine uses one thousand five hundred! And minus one thousand three hundred!
j4 T There's our clue. To swing up and down through every dot, a curve needs huge numbers. Wild curve, huge numbers. Calm curve, small numbers.
j5 R So let's ban huge numbers!
j6 T Almost. We don't ban them. We make them expensive.~
k1 T It's like walking a dog on a stretchy leash. The dog is allowed to run.
k2 N It can run towards the data. But the further it goes, the harder the leash pulls it back.
k3 R And the dog is the number?
k4 T The dog is the number. Staying close to zero is almost free. A little stretch costs a little. But a long stretch costs a lot. And we decide how strong the leash is.~
l1 T So we change the score. Before, it was only the misses. Now it's the misses, plus a fee for big numbers.
l2 T The fee is easy. Take each number, and multiply it by itself. What does the simple curve pay?
l3 R Four times four is sixteen. And one times one is one. So about seventeen.
l4 T And the bendy curve?
l5 R More than five million!
l6 T We don't need the whole fee. One hundredth of it is enough. So divide both fees by one hundred, and add the misses. Who wins now?
l7 R The simple curve pays zero point four. Mine pays fifty six thousand. I lose. I really, really lose.~
l8 N Look at what just happened. Before the fee, the bendy curve won, because it had zero misses. With the fee, the simple curve wins easily. The machine can still use a big number, but only if it's worth the price. This is Ridge regression.~
l9 T And that one hundredth is a knob you can turn. At zero, there's no fee, and the curve goes wild. Turn it up a little, and the curve calms down. Turn it up much too far, and every number gets squashed, until the curve is nearly flat.
l10 R Not too loose. Not too tight.~
l11 N In books, this knob is called lambda. In Python, it's called alpha. And in the code, Ridge is just one new word. We kept all nine bends. But now, for four cups, the answer is about zero point five, and not minus ten.
l12 R Tired and shaky. Finally, something I can believe!~

= Lasso: Throw Out the Junk
m1 T New problem. Here are ten clues about a flat. Rooms, distance and floor really matter. The other seven are junk. The owner's shoe size. A lucky number. The pigeons on the roof.
m2 R I counted those pigeons for three days.
m3 T Let's see if the machine can tell. This is plain regression. Every bar is the price tag of one clue. Green clues matter. Red clues are junk.
m4 R It gave a price to everything! Even the pigeons!
m5 T Now Ridge. It charges a fee for every price tag, and the fee is the number times itself.
m6 R Most bars got shorter. But the junk is still there.
m7 T So we want a model that's brave enough to say, this clue is worth nothing. Throw it out. That's the Lasso.~
n1 R Yee ha! Come here, lucky number!
n2 N Lasso ropes in the clues that don't help, and pulls them down to zero. Not small. Exactly zero. They leave the model.
n3 R Goodbye, pigeons.~
o1 R But why can Lasso throw things out, when Ridge can't?
o2 T Because of the fee. Say the shoe size gets a tiny price tag. Zero point one. And say that, by pure luck, it helps a little. It saves us two cents of mistakes.
o3 T What does Ridge charge? Remember, the number times itself.
o4 R Zero point one, times zero point one. That's only one cent!
o5 T It saves two cents, and costs one. Do you keep it?
o6 R Sure, I make a profit. The shoe size stays.
o7 T Now Lasso. Its fee is even simpler. It charges the number itself. Zero point one costs ten cents.
o8 R Save two cents, and pay ten? No way. The shoe size is out!
o9 N That's the whole difference. For Ridge, a tiny number is almost free, so junk can hide. For Lasso, even a tiny number has to earn its place. If a clue doesn't help enough, its price tag becomes exactly zero.~
o10 T So here are our ten clues again, this time with Lasso.
o11 R Rooms, distance, floor. And seven zeros! It found the junk by itself!
o12 N It also misses by less than plain regression on four hundred new flats. Real data is rarely this tidy. But a model with three clues is much easier to explain than a model with ten.~
o13 N In Python, we change one word again. Then we count the price tags that are not zero. Three.~

= Elastic Net: Both Fees
r1 T Lasso has one weakness. Twins. Imagine two clues that say almost the same thing. The size of a flat in square metres, and its size in square feet.
r2 R That's one clue, wearing two hats.
r3 T Right. Together, they deserve a price tag of two. They could share it, one each. Or one twin could take it all. Let's see what Ridge charges.
r4 R If they share, one times one, plus one times one. Two. If one takes it all, two times two. Four! Sharing is cheaper!
r5 T So with Ridge, the twins share. Now Lasso. It only adds the numbers.
r6 R If they share, one plus one. Two. If one takes it all, two. It's the same price!
r7 T So Lasso doesn't care. It usually keeps one twin, and throws out the other. And if the data changes a little, it might throw out the other one instead.
r8 R That poor twin didn't do anything wrong!
r9 T And that's the danger. You'd think that clue was useless. It was only unlucky.~
s1 T So let's charge both fees at once. The Lasso fee throws out the junk. The Ridge fee makes the twins share. And that's Elastic Net.
s2 N Here's the real result. With Lasso, the twins get one point seven, and zero. With Elastic Net, they get zero point eight six each. Nobody is thrown out by accident.~
s3 N In Python, there are two knobs. Alpha says how big the fees are. And l one ratio is the mix. One is all Lasso. Zero is all Ridge. A half is half and half.
s4 R One fee to clean up. One fee to share. I like it.~

= Where Do You Set the Knob?
t1 R Who decides how big the fee is? Can I pick seven? I like seven.
t2 T Don't pick. Test. It's like a practice exam. Cut your examples into five piles. Learn from four of them, and check yourself on the fifth.
t3 T Then swap, so another pile is the checker. Do it five times, until every pile had a turn. Then take the average miss.
t4 N Do that for every setting of the knob, and keep the one with the smallest miss. Here are our ten clues, with Lasso. Too low, and the junk gets in. Too high, and it throws out good clues. The best setting here is zero point three.
t5 T This is called cross validation. And there's one more habit to learn. Put all your clues on the same scale first.
t6 R Why?
t7 T Because the fee only looks at the size of the price tag. Fifty dollars less per kilometre is the same as five cents less per metre. Same city, same rent, but a much smaller number. So the fee wouldn't be fair.
t8 N Python can do both jobs. Standard scaler puts the clues on the same scale. LassoCV tries many knob settings, tests each one, and keeps the best.~

= Which One Do I Use?
u1 T Let's see what you remember. Try to answer before the robot does. One clue, and the dots look straight.
u2 R Simple regression!
u3 T Several clues.
u4 R Multiple regression!
u5 T The dots make a hill.
u6 R Polynomial! But not too many bends. I've learned.
u7 T All the clues are useful, but the numbers are going wild.
u8 R Ridge! Charge them!
u9 T Lots of clues, and you think most of them are junk.
u10 R Lasso. Yee ha.
u11 T Lots of junk, and some twins.
u12 R Elastic Net!~

= The Whole Story
w1 N Here's everything on one board. Simple regression is one clue, and one line. Multiple gives every clue its own price tag. Polynomial multiplies a clue by itself, to make a bend. Ridge charges a fee for big numbers, to keep things calm. Lasso's fee throws out the junk. And Elastic Net uses both.
w2 T And all six of them learn the same way. Guess. Measure the miss. Adjust.
w3 N Now it's your turn. A flat starts at three hundred. Every room adds two hundred. Every kilometre takes away fifty. What's the rent for three rooms, four kilometres from the centre? Write your answer in the comments.
w4 R Am I conscious yet?
w5 T You asked good questions today. That's close.~~
"""
# ---------------------------------------------------------------- the shorts: own opening, then whole rows from the lesson, then a takeaway
FULL = 'For the Python code and the other models, watch the full lesson on The Code Artist!'
SHORTS = {
 1: dict(title='How A Machine Guesses A Number It Has Never Seen', head='WHAT IS REGRESSION?', start="""
x1 R I can guess the rent of a flat I have never seen!
x2 T With three dots, and one line. Watch.""", use='a1 a2 a3 a4 a5 a6 a7 a8 a9 a10 a11 a12 a13', end="""
z1 T So remember. Examples in, line through them, guess out. That's regression.
z2 R And I thought it was magic.
z3 T Next question. How does the machine find the best line? That's in the full lesson, on The Code Artist!"""),
 2: dict(title='How A Machine Learns From Its Mistakes', head='HOW AI LEARNS', start="""
x1 R I was wrong by two hundred. Then by one hundred. Then by sixty seven. And nobody told me the answer!
x2 T That is machine learning. Let's do it by hand.
x3 T Here are three flats. One room costs two hundred. Two rooms, four hundred. Three rooms, five hundred. We want a line that guesses the rent.
x4 T A line needs two numbers. A start, and a step for every room you add. But which start, and which step?""", use='b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 b12 b13 b16',
   swap={'b1': "Nobody tells the machine. So it does what you would do. It tries something, and checks how wrong it was."}, end="""
z1 R So learning is just being wrong, a little less each time.
z2 T Exactly. """ + FULL),
 3: dict(title='Why Two Flats With Four Rooms Cost Different Money', head='PRICE TAGS FOR CLUES', start="""
x1 R Two flats. Both have four rooms. One costs seven hundred, the other costs one thousand. Why?
x2 T Because a price is really a bill. Let me show you.""", use='d2 d3 d4 d5 d6 d7 d8 d9 d10 d11 d12 d13 d14', end="""
z1 R So the A I is just a very fast waiter.
z2 T """ + FULL),
 4: dict(title='How To Teach A Straight Line To Bend', head='TEACH A LINE TO BEND', start="""
x1 R No coffee, I sleep. Two cups, I'm a genius. Four cups, I can hear colours!
x2 T A straight line can't draw that. One small trick can.
x3 T We'll score your focus from zero to five, and see how coffee changes it.""", use='g1 g2 g3 g4 g5 g6 g7 g8 g9 g10 g11 g12 g13 g14', end="""
z1 R So a big scary name, and it was just cups times cups.
z2 T """ + FULL),
 5: dict(title='The Perfect Model That Failed The Exam', head='100% AND STILL WRONG', start="""
x1 R Zero mistakes! My model is perfect!
x2 T Then why did it just say minus ten, out of five?
x3 T We want to guess how focused people are, from how many coffees they had. Focus goes from zero to five.""", use='i2 i3 i4 i5 i6 i7 i8 i9 i10 i11 i12 i13 i14 i15', swap={'i6': "Then let's ask both of them something new. Somebody drinks four cups. How focused are they?"}, end="""
z1 R Note to self. Understand. Don't memorise.
z2 T And there's a way to cure it. """ + 'Watch the full lesson on The Code Artist!'),
 6: dict(title='One Small Fee Stops An AI Going Crazy', head='THE FEE THAT FIXES AI', start="""
x1 R My model has zero mistakes, and it's still completely crazy!
x2 T We can fix it with one small fee.
x3 T Here are ten people. How many coffees they had, and how focused they were. The simple curve follows the pattern. The bendy curve chases every dot, and then falls off a cliff.""", use='j1 j2 j3 j4 j5 j6 l1 l2 l3 l4 l5 l6 l7 l8', end="""
z1 R So big numbers aren't banned. They just have to be worth it.
z2 T """ + FULL),
 7: dict(title='How AI Throws Away Useless Information', head='HOW AI SPOTS JUNK', start="""
x1 R I counted pigeons for three days, and the A I threw them away!
x2 T Good. It just learned what doesn't matter. Here's how.
x3 T We want to guess the rent of a flat. The machine gives every clue a price tag, which says how much that clue changes the rent.""", use='m1 m3 m4 m7 o2 o3 o4 o5 o6 o7 o8 o9 o10 o11',
   swap={'m7': "We want a model that's brave enough to say, this clue is worth nothing. So we charge a fee for every price tag. There are two ways to do it. They're called Ridge and Lasso.",
         'o2': "Say the shoe size gets a tiny price tag. Zero point one. And say that, by pure luck, it helps a little. It saves us two cents of mistakes.", 'o3': "Ridge charges the number times itself. So what does it cost?", 'o7': "Now Lasso. It just charges the number itself. Zero point one costs ten cents."}, end="""
z1 R Goodbye, pigeons.
z2 T """ + FULL),
 8: dict(title='Why AI Sometimes Fires The Wrong Twin', head='THE UNLUCKY TWIN', start="""
x1 R Two clues. Equally good. The A I kept one, and fired the other!
x2 T It wasn't personal. It was about the price. Let me show you.
x3 T A model gives every clue a price tag, which says how much it matters. To keep the model simple, we charge a fee for each one. Ridge charges the number times itself. Lasso charges just the number.""", use='r1 r2 r3 r4 r5 r6 r7 r8 r9 s1 s2', swap={'r1': "Now imagine twins. Two clues that say almost the same thing. The size of a flat in square metres, and its size in square feet."}, end="""
z1 R One fee to clean up. One fee to share.
z2 T """ + FULL),
}
WHO = dict(N='NAR', T='TEACHER', R='MODEL')
def spoken(t):
    for a, b in SAY.items(): t = t.replace(a, b)
    return t
def rows(text, extra=.42):
    out, n = [], 0
    for raw in text.strip().split('\n'):
        raw = raw.strip()
        if not raw: continue
        if raw[0] == '=': n += 1; out.append(('ch%d' % n, 'CARD', raw[2:], None, 0)); continue
        i, w, t = raw.split(' ', 2); gap = extra                      # a little silence after every line, so it can sink in
        while t.endswith('~'): t = t[:-1]; gap += .6
        out.append((i, WHO[w], t, spoken(t) if spoken(t) != t else None, gap))
    return out
def lines(): return rows(TEXT)
def short(n):
    s = SHORTS[n]; by = {r[0]: r for r in rows(TEXT, .28)}; mid = []
    for i in s['use'].split(): r = by[i]; t = s.get('swap', {}).get(i, r[2]); mid.append((i, r[1], t, spoken(t) if spoken(t) != t else None, min(r[4], .55)))
    L = rows(s['start'], .25) + mid + rows(s['end'], .25); L[-1] = L[-1][:4] + (1.0,); return L
