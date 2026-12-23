"""
THE SCRIPT of "Every Linear Regression Model Explained - Simple to Elastic Net".
One line per row:   id SPEAKER text          N = narrator, T = teacher, R = robot.   "= title" starts a chapter.
A row that ends in ~ gets a longer pause. You can reword freely, but if a word is used as a cue in boards.py keep it
(python video.py stills tells you at once which cue is missing). Numbers are spelled the way the voice should say them.
"""
SAY = {'NumPy': 'num pie', 'scikit-learn': 'sigh kit learn', 'StandardScaler': 'standard scaler', 'LassoCV': 'lasso C V', 'A I': 'A.I.', 'K fold': 'kay fold'}   # screen text -> spoken text
TEXT = """
h1 R Ten people. Ten dots. And my curve touches every single one of them. Perfect score!
h2 T Beautiful. So how focused will someone be after four cups of coffee?
h3 R Minus ten.
h4 T Focus is scored from zero to five.
h5 R I would like to be retrained, please.~
h6 N That curve is a regression model, and it just made the most expensive mistake in machine learning. Today we meet the whole regression family. Simple, multiple and polynomial regression are the three that learn the pattern. Ridge, Lasso and Elastic Net are the three that stop this from happening.
h7 N We'll do every one of them by hand, with numbers small enough for paper. Then in Python. Keep a pen close.~

= One Feature, One Line
a1 T Start with the smallest model there is. Three flats. One room costs two hundred a month, two rooms cost four hundred, three rooms cost five hundred. What would you charge for a new one?
a2 R I would look at the other flats, and draw a line through them.
a3 T That is the entire idea. Regression means predicting a number. Linear regression means predicting it with a line.
a4 N The line has two numbers inside it. Prediction equals w times x, plus b. The weight, w, is the slope: how much the rent goes up for one more room. The bias, b, is where the line starts, when x is zero.
a5 R So learning means finding a good w and a good b.
a6 T Exactly. Let's try a guess first. W equals one, and b equals one. What do you predict for our three flats?
a7 R One times one, plus one, is two. One times two, plus one, is three. One times three, plus one, is four.
a8 T And the real rents are two, four and five. How far off are you?
a9 R Zero, one, and one. I'm always too low!~
a10 N Those gaps have a name. They are called residuals: the real value, minus the predicted value. Good line, short gaps. Bad line, long gaps. So we need one score that adds the gaps up.
a11 T We can't simply add them, though. A gap of plus five and a gap of minus five would cancel, and a terrible line would score zero.
a12 R So make them all positive. Square them!
a13 T Square them. Zero squared, one squared, one squared. Add those up, and divide by three flats.
a14 R Two, divided by three. Zero point six seven. Is that good?
a15 N On its own, it means nothing. It's a score to compare lines with. It's called the mean squared error, and squaring does a second job: a gap twice as long hurts four times as much. The best line is the one with the lowest score. That method is called least squares.~

= The Best Line, by Hand
b1 T Now the fun part. There's no need to guess a thousand lines. For one feature, we can calculate the best line directly. Step one: find the averages.
b2 R The average of one, two, three is two. The average of two, four, five is three point six seven.
b3 T Step two: how far is each flat from the average? In rooms first, and then in rent.
b4 R Rooms: minus one, zero, plus one. Rent: minus one point six seven, plus zero point three three, plus one point three three.
b5 T Step three: multiply each pair, and add them up. This asks, when rooms go up, does rent go up too?
b6 R Minus one times minus one point six seven is one point six seven. Zero. And one point three three. Together, three!
b7 T Step four: square the room distances, and add those. This one only asks, how spread out are the rooms?
b8 R One, plus zero, plus one. Two.
b9 T Last step. Divide. Three over two.
b10 R One point five! That's w?
b11 T That's w. Every extra room adds one hundred and fifty to the rent. Now remember that little fraction, three over two. Ridge, Lasso and Elastic Net are all going to attack it, each in a different place.~
b12 N The bias is easier. The best line always passes through the average point. So b is the average rent, minus w times the average rooms. Three point six seven, minus three. Zero point six seven.
b13 N And here's the same thing in Python. Create a linear regression, fit it, and print the weight and the bias. One point five, and zero point six seven. Scikit-learn just did what you did on paper.
b14 R I did it slower, but with feelings.~

= How Good Is It?
c1 T A model without a grade is just an opinion. So let's grade the line. The most common grade is called R squared.
c2 R Is that R, times R?
c3 T It's a comparison. Imagine the laziest model in the world. Whatever you ask, it answers with the average rent.
c4 R How much for a castle? Three hundred and sixty seven.
c5 N The lazy model's squared gaps add up to four point six seven. Our line's squared gaps add up to only zero point one seven. So we removed almost all of the mistake.
c6 T Do it properly, robot. One, minus our mistake over the lazy mistake.
c7 R Zero point one seven, over four point six seven, is zero point zero four. One minus that. Zero point nine six!
c8 N An R squared of one is perfect. Zero means you're no better than the average. And yes, it can go below zero, if your model is worse than being lazy.
c9 R Worse than lazy. That's almost a talent.
c10 T One warning before we move on. Always plot the gaps. If they look like random dust, the line is fine. If they make a shape, like a smile, the truth is curved, and a straight line is the wrong tool. Keep that smile in mind.
c11 R What if one flat is just weird?
c12 T Great question. Let's add a palace: three rooms, but the rent is two thousand, because it has gold taps. Watch the line.
c13 R It jumped up! One flat dragged the whole line!
c14 N The weight went from one point five to five point five. Because gaps are squared, one huge gap shouts louder than all the polite ones together. Points like this are called outliers. So look at your data before you fit it. Is it a typing mistake, or a real palace? If it's a typing mistake, fix it. If it's real, ask whether palaces belong in your question at all.
c15 R No palaces in my spreadsheet. Understood.~

= Many Clues at Once
d1 T Rent doesn't only depend on rooms. Distance from the centre matters too. So now we have two features. This is multiple linear regression.
d2 R Multiple lines?
d3 T Multiple features. Still one model. Every feature gets its own weight.
d4 N The formula just grows. Weight one times rooms, plus weight two times distance, plus the bias. Ten features means ten weights. A thousand features, a thousand weights. Nothing else changes.
d5 T Our four flats give a weight of two for rooms, minus zero point five for distance, and a bias of three. What does that minus tell you?
d6 R Further away is cheaper! Every extra kilometre takes fifty off the rent.
d7 T Now predict. Four rooms, eight kilometres out.
d8 R Two times four is eight. Minus zero point five times eight is minus four. Plus three. Seven! Seven hundred a month.
d9 N Multiply the matching pairs, and add. That's a dot product, and it's the same move that runs inside every neural network. But what does this model look like? With one feature it was a line. With two, let's step inside.~
e1 N It's a flat sheet. Left to right is rooms. Near to far is distance. Height is rent. Walk right, and the sheet climbs. Walk away from the centre, and it sinks.
e2 R I'm standing on a prediction!
e3 N Each ball is a real flat. Training means tilting this sheet until the balls sit as close to it as possible. With three features or more nobody can draw it, but the arithmetic stays exactly the same.~
d10 T Here's the sentence people get wrong in interviews. The weight for rooms is the effect of one more room, while everything else stays the same.
d11 R So same distance, one more room, plus two hundred.
d12 T Perfect. And never compare raw weights to decide what matters most. If distance was measured in metres, its weight would be a thousand times smaller, and nothing about the city would have changed.
d14 R So more clues is always better?
d15 T Careful. On the training data, R squared never goes down when you add a clue. Even a useless one. Give the model your shoe size, and it'll find some tiny excuse to use it.
d16 R So a higher score might just mean more excuses.
d17 T Exactly. That's why we always grade on data the model hasn't seen. You'll see how badly that can go in a few minutes.
d13 N In code, only the table changes. Two columns instead of one. The output shows both weights and the bias: two, minus zero point five, and three.~

= When the Truth Bends
f1 T Not everything in life is a straight line. Robot, we're going to measure your focus. Start with no coffee.
f2 R Focus, one out of five. What is a word?
f3 T Two cups.
f4 R Five out of five! I can see through time!
f5 T And four cups?
f6 R One out of five. I can hear colours. Who is shaking the room?~
g1 N No coffee, one. Then four, five, four, and back to one. It goes up, and it comes down. Now fit the best straight line through that.
g2 R It's flat! The slope is zero! So coffee does nothing?
g3 T That's what the line says, and its R squared is exactly zero. The line isn't broken. It's just the wrong shape. So we give it one more feature, and we make that feature ourselves. Take the cups, and square them.
g4 R Zero, one, four, nine, sixteen.
g5 T Now it's multiple regression, with two columns: cups, and cups squared. The best weights are four, and minus one, with a bias of one. Test it on three cups.
g6 R One, plus four times three, is thirteen. Minus nine. Four! That's the real score!
g7 N That's polynomial regression. Degree two bends once. Degree three can bend twice. And here's the part that surprises people. This curve is still called linear regression.
g8 R That is clearly not a line.
g9 T Linear describes the weights, not the picture. We only multiply weights by columns, and add. The columns are curvy. The recipe is not.
g10 N In Python, polynomial features builds the extra columns, and the same linear regression does the rest. Put both in a pipeline, so they always travel together.~

= The Curve That Knew Too Much
i1 R If degree two is good, degree nine must be amazing!
i2 T Let's try it. Real people are noisy, so here are ten of them. Degree one, the straight line, misses badly. That's underfitting. Degree two catches the shape. And degree nine?
i3 R It touches every dot! Zero mistakes! I'm a genius!
i4 N Ten dots, and ten numbers to play with, so of course it can touch them all. It didn't learn about coffee. It memorised ten people, including their bad mood that morning. That's overfitting.
i5 T So we bring thirty new people it has never seen. On those, degree two is off by about half a point. Degree nine is off by two point four.
i6 R Five times worse. That's where the minus ten came from!
i7 N Watch both mistakes as the degree goes up. On the practice people, the mistake only falls. On the new people it drops, stays low, and then explodes. Never trust the yellow line alone.
i8 T Now let me show you a secret. Look inside the degree nine model. Look at its weights.
i9 R Minus one hundred and twenty six. Six hundred and twenty seven. Minus one thousand, three hundred and twenty. Plus one thousand, five hundred and one!
i10 T The good model used four, and minus one. The wild one uses fifteen hundred. To squeeze through every dot, it needs giant weights pushing against each other.
i11 N This is the clue that unlocks the second half of the family. Wild models have huge weights. So what if big weights cost money?~

= The Twins
j1 T Before the cure, one more disease. This one hides in ordinary tables. Here's a flat's size in square metres. And here's the same size, in square feet.
j2 R That's the same clue twice.
j3 T Almost. Each was measured slightly roughly, so they're not perfect copies. We call features like this correlated. And they make plain regression panic.
j4 N Here's why. If the true effect is about two, the model could use one plus one. Or ten, minus eight. Or minus four, plus six. The predictions come out nearly the same, so it can't decide. And a tiny change in the data throws it from one answer to another.
j5 R Minus four and six! Now seven and minus five! Make it stop!
j6 T The predictions are fine. The weights are nonsense. If a doctor or a bank read those weights to understand the world, they'd believe that bigger flats are cheaper.
j7 N So two different problems, curves that wiggle and weights that panic, have the same symptom. Weights that are far too big. Time for the medicine. It's called regularisation.~

= Ridge: the Leash
k1 T Ridge regression keeps the old goal: make the mistakes small. Then it adds a second goal: keep the weights small as well.
k2 N Think of a dog on a stretchy leash. It can still run towards the data. But the further it goes from zero, the harder the leash pulls back.
k3 R And the weight is the dog?
k4 T The weight is the dog. A little stretch is nearly free. A long stretch is very expensive, because Ridge charges for the weight squared. And lambda is how strong the leash is.~
l1 T On the board. The new score is the squared mistakes, plus lambda times the squared weights. We choose lambda. The model doesn't.
l2 R And what does that do to my fraction? Three over two?
l3 T Ridge adds lambda to the bottom. That's all. Three, over two plus lambda. Try lambda equals one.
l4 R Three over three. One! It was one point five, and now it's one.
l5 T Lambda equals four?
l6 R Three over six. Zero point five.
l7 T And lambda equals one thousand?
l8 R Three over one thousand and two. Zero point zero zero three. Tiny! But it's not zero.
l9 N That's the signature of Ridge. It shrinks every weight, and it never quite reaches zero, because you can divide three by anything you like and something is always left.
l10 T Now the twins. Same noisy data, same small changes, with Ridge switched on.
l11 R One and one. One and one. One and one. They're sharing!
l12 N Splitting two into one plus one costs one squared plus one squared: two. Using minus four and six costs fifty two. So sharing is by far the cheapest way. And look at our degree nine monster with a little Ridge. The mistake on new people falls from two point four, to about a half.
l13 R You put my monster on a leash!
l15 T There's a price, and it's worth saying out loud. With the leash on, the model fits the practice people slightly worse. We accept a small mistake on purpose, and in return it stays calm on people it has never met.
l16 R A little bit wrong, but reliable. Like my uncle's clock.
l14 N In code, you change one word. Linear regression becomes Ridge. Scikit-learn calls lambda alpha, because lambda is already a word in Python. Alpha equals one gives our weight of one.~

= Lasso: the Rope
m1 T Ridge keeps every feature, even the useless ones. Suppose we have ten clues about a flat. Rooms, distance and floor matter. The other seven are junk: the owner's shoe size, a lucky number, the pigeons on the roof.
m2 R I counted those pigeons for three days.
m3 T And they're worth nothing. We want a model brave enough to say so. Meet the Lasso.~
n1 R Yee ha! Come here, lucky number!
n2 N Lasso ropes in the weights that aren't earning their place, and pulls them down to exactly zero. Not small. Zero. The feature leaves the model.
n3 R Goodbye, pigeons.~
o1 T Here's how. Ridge charged for the weight squared. Lasso charges for the plain size of the weight. Minus three costs three. Plus three costs three.
o2 R Such a small change!
o3 T With a big result. On our fraction, Lasso doesn't touch the bottom. It takes lambda away from the top. Three minus lambda, over two. Lambda equals one?
o4 R Two over two. One.
o5 T Same as Ridge, so far. Lambda equals two?
o6 R One over two. Zero point five.
o7 T And three?
o8 R Three minus three is zero. Zero over two. Zero! It's gone!
o9 T And if lambda is bigger than the top, it stays at zero. It doesn't go negative. The feature is simply out.
o10 N Dividing never gets you to zero. Subtracting does. If you remember one line from this video, make it that one.~
o11 T Now the ten clues. Twenty four flats, and we invented the data, so we know that only the first three are real. Here's plain regression.
o12 R It gave a weight to everything! It thinks the weekday is worth half a point!
o13 T And Lasso?
o14 R Rooms, distance, floor. And seven perfect zeros!
o15 N It found the three real clues by itself. And on four hundred new flats, it makes smaller mistakes than plain regression: one point seven, against two point zero. With real data it's rarely this tidy, but this is why people love it. It predicts, and it tidies up.
o17 T And watch what happens when we turn lambda up slowly, from left to right. Each line is one weight.
o18 N The junk drops out first. Then the floor goes. Then the distance. The last one standing is rooms, the strongest clue of all. So Lasso also gives you a ranking: who survives the longest.
o19 R It's a talent show, for columns.
o16 N In code, change the word again. Then count the weights that aren't zero.~

= Why the Corner Wins
q1 T I want you to see why it happens, because this picture is in every textbook, and almost nobody explains it. Two weights. W one goes across. W two goes up.
q2 N This point is what plain regression wants. Every circle around it is a little worse than the one before. Now we add a budget. The weights must stay inside a shape around zero.
q3 T For Ridge, the shape is a round circle. Grow the rings until they touch it. Where do they meet?
q4 R On the side. One point one across, and zero point four up. Both weights are still alive.
q5 T For Lasso, the shape is a diamond, with sharp corners sitting right on the axes. Grow the rings again.
q6 R They hit the corner! And at the corner, w two is zero!
q7 N Round things get touched anywhere. Pointy things get touched on the point. And on those points, a weight is exactly zero. That's the whole secret of the Lasso.~

= Elastic Net: Both
r1 T So is Lasso always the best? Give it the twins.
r2 N Two nearly identical features. One rope. Lasso keeps the first one, and throws the other away. Change the data a little, and it may pick the other. If both matter to you, that's a problem.
r3 R You can't just drop a twin!
r4 T So we combine them. A rope to remove the junk, and a leash to keep the twins together. That's the Elastic Net.~
s1 T By hand. Lasso takes from the top. Ridge adds to the bottom. Elastic Net does both. Use one for each.
s2 R Three minus one is two. Two plus one is three. Two over three. Zero point six seven!
s3 N Three minus lambda one, over two plus lambda two. You just calculated an Elastic Net by hand. And all three models are living inside one fraction. Set lambda two to zero, and it's Lasso. Set lambda one to zero, and it's Ridge. Set both to zero, and it's plain regression.
s4 R It was one model all along. Wearing hats!
s5 T And here are the twins again. Lasso gave one point seven, and zero. Elastic Net gives zero point eight six, and zero point eight six.
s6 N In scikit-learn there are two dials. Alpha is the total strength. The L one ratio is the mix. One is pure Lasso, zero is pure Ridge, and zero point five is half and half.~

= Choosing Lambda
t1 R But who picks lambda? Can I pick seven? I like seven.
t2 T Let's see what it does first. Lambda at zero: no leash, so the model can go wild. Lambda enormous: every weight is crushed, and we're back to the lazy model. The good one is somewhere in between.
t3 N So we test. Cut the training data into five pieces. Train on four of them, and check on the fifth. Then rotate, until every piece has been the checker once. Average the five mistakes. That's called K fold cross validation.
t4 T Do that for each lambda, and keep the winner. Read me the results, robot.
t5 R Zero point zero one: one point eight eight. Zero point one: one point five nine. Zero point three: one point four nine. One: two point two three. It goes down, then up!
t6 T The bottom of the valley is zero point three. So that's our lambda. And we never touched the final test data.
t7 N Two rules, before you use any of these. Rule one: scale your features first. The penalty looks only at the size of a weight, and the size depends on the units. Metres or kilometres, it must be a fair fight. A standard scaler fixes that.
t8 N Rule two: never punish the bias. It isn't a clue. It's only the starting height. Scikit-learn already leaves it alone.
t9 R Scale first. Leave b alone. Got it.
t10 N And here's the version to use at work. A pipeline with the scaler and LassoCV. It tries many lambdas, cross validates each one, and keeps the best. Three lines.~

= Which One Do I Use?
u1 T Final exam. I describe a problem, and you choose the model. One clue, and the dots look straight.
u2 R Simple regression!
u3 T Many clues, plenty of rows, and nothing strange.
u4 R Multiple regression!
u5 T The gaps make a smile.
u6 R Polynomial! But low degree. I've learned.
u7 T Many clues, they overlap, and you believe they all matter a little.
u8 R Ridge!
u9 T Two hundred clues, and you suspect most of them are junk.
u10 R Lasso. Yee ha.
u11 T Junk, and twins.
u12 R Elastic Net!~
v1 N These six aren't the only regression models. A decision tree can predict numbers too, and its prediction looks like a staircase. Nearest neighbours averages the closest people. Forests and neural networks go further still. But start with this family. It's fast, and it shows you its reasons.
v2 T And one name to watch out for. Logistic regression. It has regression in the name, but people use it to choose between groups. Yes or no. Spam or not.
v3 R Who names these things?
v4 T Not me.~

= One Fraction
w1 N Let's put it all on one board. Plain regression: three over two. Ridge: make the bottom bigger. Lasso: take from the top. Elastic Net: do both. Simple, multiple and polynomial only decide which columns you feed in.
w2 T So you can mix them. Polynomial features with Ridge on top is one of the best small models you'll ever build.
w3 N And that brings us back to the start. The same ten people. The same degree nine. This time, with a leash.
w4 T So, robot. Four cups of coffee. How focused?
w5 R About zero point five, out of five. Tired. Shaky. But realistic!
w6 T That's an answer I can believe.
w7 N Now it's your turn. Take the three flats, and work out Ridge with lambda equal to two. Put your answer in the comments. And tell us: if you could only keep one, would it be the leash, or the rope?
w8 R Am I conscious yet?
w9 T You learned when to hold back. That's close.~~
"""
WHO = dict(N='NAR', T='TEACHER', R='MODEL')
def spoken(t):
    for a, b in SAY.items(): t = t.replace(a, b).replace(a[0].upper() + a[1:], b.capitalize())
    return t
def lines():
    out, n = [], 0
    for raw in TEXT.strip().split('\n'):
        raw = raw.strip()
        if not raw: continue
        if raw[0] == '=': n += 1; out.append(('ch%d' % n, 'CARD', raw[2:], None, 0)); continue
        i, w, t = raw.split(' ', 2); gap = .28
        while t.endswith('~'): t = t[:-1]; gap += .55
        out.append((i, WHO[w], t, spoken(t) if spoken(t) != t else None, gap))
    return out
if __name__ == '__main__':
    L = lines(); v = [l for l in L if l[1] != 'CARD']; n = sum(len((l[3] or l[2]).split()) for l in v); print(len(v), 'lines', n, 'words', round((n / 2.6 + .25 * len(v) + sum(l[4] for l in v) + 1.6 * (len(L) - len(v))) / 60, 1), 'min')
