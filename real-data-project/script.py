"""
script.py - every word of the lesson.  One row per line:  id SPEAKER text     N = narrator, T = teacher, R = robot.  "= title" starts a chapter.
~ at the end = a longer pause. The shorts use these same rows, so a fix here fixes both. Words used as cues live in pages.py and video.py.
EVERY NUMBER said here comes from the real project code (steps.py -> numbers.json).
HOW THE TEACHING WORKS: picture first, then a small sum, then the name of the thing, then the code with its real output.
"""
SAY = {'scikit-learn': 'sigh kit learn', 'A I': 'A.I.', 'T-shirt': 'tee shirt', 'ElasticNet': 'elastic net'}
TEXT = """
h1 R Welcome to my bike shop! Today, I'm ready for three thousand, seven hundred and sixty three rides!
h2 N Then the day happened.~
h3 R Twenty two. Twenty two rides. In the whole city!
h4 T Robot. Did you look out of the window?
h5 R There's a window?~
i1 T That was a real day, in a real city. And by the end of this video, you'll build the machine that made that guess. You'll also know why it was so wrong.
i2 N This is one complete machine learning project, from a raw file to a finished model. You'll repair real data, train real models, and test them honestly.
i3 T If you watched our regression for beginners video, you'll see all those ideas at work. If you didn't, don't worry. I explain every one of them again.
i4 R Can people code along?
i5 N Yes. The data is free. The link is in the description, next to the full code. So press pause whenever you like.~

= The Question
p1 T Here's the job. A city has bikes on the street. You take one, you ride it, and you leave it somewhere else.
p2 R And I'm the manager!
p3 T You are. And every morning, you decide how many people to call to work. They repair the bikes, and move them to the right places.
p4 R Easy. I'll call everybody. Every day!
p5 T Then on a quiet day, you pay a lot of people to stand around.
p6 R Fine. Then I'll call nobody.
p7 T Then on a busy day, the bikes are broken, or in the wrong place. And your customers walk home angry.
p8 N So the manager needs one number, every morning. How many rides will there be today?~
q1 T When the answer is a number, we call it a regression problem. Regression only means this. Use examples you have, to guess a number you don't have.
q2 R And what are my examples?
q3 T Old days. For every old day, we know two things. What the day was like, and how many rides there were.
q4 T What the day was like, those are the clues. Was it warm? Was it raining? Was it a holiday?
q5 T And the number of rides is the answer.
q6 R So the machine looks at the old days, and learns how the clues lead to the answer.
q7 T Exactly. Then you give it the clues of a new day, and it gives you the answer.
q8 N Clues in, number out. In books, the clues are called features, and the answer is called the target. Keep that picture in your head. The whole project is just this.~

= Get Ready To Code
s1 T If you only want to watch, sit back. If you want to code along, you need three things.
s2 N One. Python, the language. Two. The data file, called day dot c s v. Download it from the link, unzip it, and put it in a new folder. Three. Two free tools, called pandas and scikit-learn.
s3 R Pandas? Like the bears?
s4 T Pandas is for tables. Think of it as a spreadsheet without a mouse. And scikit-learn is a box full of models.
s5 N You install both with one command. Then make a new Python file in the same folder as the data, and you're ready.~

= Meet the Data
a1 N The data comes from a bike system in Washington. It covers two full years, twenty eleven and twenty twelve. Two researchers prepared it, and shared it with everybody.
a2 N We read the file, and we call the table days. Then we ask for its shape. Seven hundred and thirty one rows, and sixteen columns.
a3 R What's a row?
a4 T One row is one day. And one column is one fact about that day.
a5 R But two years is seven hundred and thirty days. You have one too many!
a6 T Good check! Twenty twelve was a leap year. It had one extra day. So the number is right.
a7 T Now the columns. The date. The temperature. Hum is the humidity, which means how much water is in the air. And c n t is short for count. That's the number of rides.
a8 T So the first row says, first of January, twenty eleven. Nine hundred and eighty five rides.
a9 R And the temperature is zero point three four. Zero point three four what?
a10 T That's the most important question in this job. Before you use a number, ask what it means.~
b1 N The people who made this file squeezed the temperature. Minus eight degrees became zero. Thirty nine degrees became one. Everything else sits in between.
b2 T So to get real degrees back, we stretch it again. From minus eight up to thirty nine is forty seven steps. So multiply by forty seven, and then take away eight.
b3 R Zero point three four, times forty seven. That's about sixteen. Take away eight. Eight degrees!
b4 T Eight degrees Celsius, on the first of January. Does that sound possible?
b5 R Yes. Cold, but possible.
b6 T Always ask that. If you get eighty degrees, you know that something went wrong.
b7 N In Python, one line repairs the whole column. And we do the same for the other squeezed columns. The feels like temperature, the humidity, and the wind. Now the first three days say eight, nine, and one degree.
b8 R Numbers for humans. I like it.~

= Two Broken Numbers
c1 T Real data is never perfect. A sensor breaks, or somebody types the wrong number. So before we teach the machine, we play detective.
c2 R I was built for this!
c3 T Here's the easiest trick. For every column, look at the smallest number, and the biggest number. The strange ones hide there.
c4 N Let's do that. The smallest humidity is zero. And the smallest number of rides is twenty two.
c5 T Start with the humidity. Zero percent. What would that mean?
c6 R No water in the air. None at all.~
d1 R I'm in the middle of a desert. And even here, there's some water in the air!
d2 N But our file says zero. And the same row also says that it was raining.
d3 R So the air was completely dry, while it rained on my head?
d4 T That can't be true. The sensor was broken.~
e1 T The second broken number hides better. We have the temperature, and we have the feels like temperature. Those two should be close together. So look for the day with the biggest gap.
e1b N In Python, we take one column away from the other. That gives us the gap. Then we ask, on which day is the gap the biggest?
e2 N Seventeenth of August, twenty twelve. The temperature is twenty six degrees. And it feels like zero.
e3 R In August? Did somebody leave a giant fridge open?
e4 T It's another mistake. So, what do we do with these two days?
e5 R Delete them!
e6 T We could. But only one number is broken. The rest of the day is fine. So let's repair it. Look at the neighbours. The day before, the humidity was seventy eight. The day after, it was sixty five.
e7 R So I go halfway between them. About seventy one!
e8 T Perfect. And in August, the day before felt like twenty seven, and the day after felt like twenty five.
e9 R Halfway is twenty six. And the real temperature was twenty six too. It fits!
e10 N In Python, we mark the broken numbers as missing. Then interpolate fills every hole, halfway between its neighbours.~
f1 T Now the last strange number. Twenty two rides. A normal day has about four thousand five hundred.
f2 R Broken! Delete it!
f3 T Careful. First, look at the date. Twenty ninth of October, twenty twelve. On that day, a hurricane hit the city.
f4 R So twenty two is... true?
f5 N It's true. The file even says who rode. Twenty members, and two visitors.
f6 R Two people visited the city, saw a hurricane, and said, let's rent a bike!
f7 T That's the difference. A broken number is a mistake, so you repair it. A strange number can be the truth, so you keep it. Never delete a number only because you don't like it.~

= Look Before You Leap
g1 T Before any machine learning, we look at the data with our own eyes. Here's every day, from left to right. Higher up means more rides.
g2 R It looks like two hills!
g3 T Why do you think it goes up and down?
g4 R Summer and winter! Nobody wants to ride with a frozen nose.
g5 T Right. Now compare the two hills.
g6 R The second one is higher.
g7 N In the second year, more people knew about the bikes. So the same kind of day brought many more rides. Remember that. It becomes a very strong clue.~
g8 T Next picture. Every dot is one day. Further right means warmer. Higher up means more rides. What do you see?
g9 R It's a cloud. But the cloud climbs. Warmer days, more rides!
g10 T So temperature is a useful clue. Now look at the hottest days, on the far right.
g11 R It stops climbing. It even comes down a little.
g12 T Put that in your pocket. We'll need it later.~
g13 N And here's the weather. A clear day brings about four thousand nine hundred rides. A misty day, four thousand. And a rainy day, only one thousand eight hundred.
g14 R Nobody likes a wet seat.
g15 T So we already have ideas, before we train any model. The temperature matters. The year matters. The rain matters. If the machine tells us something different later, we ask why.~

= The Sealed Envelope
j1 T Now the most important rule of the whole project. Imagine that you have an exam tomorrow. And tonight, I give you all the answers.
j2 R I'd get one hundred percent!
j3 T And would I know if you understood anything?
j4 R No. And please don't ask.
j5 T So we hide some days from the machine. We take one hundred and forty seven days, put them in an envelope, and close it.
j6 T The machine learns from the other five hundred and eighty four days. And we open the envelope only once, at the very end.
j7 R Can I look just a little?
j8 T No. If you look, you start to choose the model that fits exactly those days. And then the exam tells you nothing.
j9 N Luck picks the days, like cards from a shuffled pack. In Python, it's called train test split. Test size, zero point two, means that twenty percent goes into the envelope. And random state is the number of the shuffle. Use forty two like us, and you get the same cards.~
k1 R But I need to know if I'm getting better before the end!
k2 T Of course. So you need practice exams. Take your five hundred and eighty four days, and cut them into five piles.
k3 T Learn from four piles, and test yourself on the fifth. Then swap, until every pile was the test once. Then take the average.
k4 N This is called cross validation. Every day gets a turn as an exam question. And the envelope stays closed.~
k5 T And how do we give marks? We count the miss. You guess five thousand rides, and the real number is four thousand. How far off are you?
k6 R One thousand rides!
k7 T And if you guess three thousand?
k8 R Also one thousand. Too high or too low, a miss is a miss.
k9 T Right. Then we take the average of all the misses. That's the score. And like in golf, smaller is better.
k10 N In books, this is the mean absolute error. But it's just the average miss.~
l1 T Now we need somebody to beat. Meet the lazy guesser. He never looks at the day. He always says the average, about four thousand six hundred.
l2 R Sunshine? Four thousand six hundred. Hurricane? Four thousand six hundred. Relax!
l3 N Here's our practice exam in Python. We write it once, and we use it for every model. K fold makes the five piles. Cross val score runs the five tests. And the lazy guesser misses by one thousand, five hundred and fifty three rides.
l4 T So that's the number to beat. And this is the Miss. She's as big as our mistake. When the model gets better, she shrinks.
l5 R She's huge! And she's looking at me!
l6 T Then let's make her small.~

= One Clue, One Line
m1 T We start simple. One clue, the temperature. And we want one straight line through this cloud.
m2 T A line only needs two numbers. The start is your guess at zero degrees. The step is how many rides you add for every degree.
m3 R So my guess is the start, plus one step for every degree.
m4 T Let's practise on three real days. I rounded them for you. At ten degrees, three thousand eight hundred rides. At twenty degrees, four thousand four hundred. At thirty degrees, five thousand nine hundred.
m5 T First try. Start at one thousand, and add one hundred for every degree.
m6 R Ten degrees. One thousand, plus ten times one hundred. I guess two thousand. I miss by one thousand eight hundred.
m7 R Twenty degrees. I guess three thousand. I miss by one thousand four hundred.
m8 R Thirty degrees. I guess four thousand. I miss by one thousand nine hundred. Ouch.
m9 T That's five thousand one hundred in total. All your guesses were too low. So what would you change?
m10 R Bigger steps! Two hundred for every degree!
m11 T Good idea. Now your guesses are three thousand, five thousand, and seven thousand.
m12 R I miss by eight hundred, six hundred, and one thousand one hundred. That's two thousand five hundred in total. Less than half!
m13 N That's all learning is. Guess. Measure the miss. Change the numbers. The machine does the same job with all five hundred and eighty four days, and finds the best two numbers.~
m14 T Here's what it found. Start at about two thousand four hundred. And add one hundred and forty for every degree.
m15 R So at twenty degrees... two thousand four hundred, plus twenty steps of one hundred and forty. That's two thousand eight hundred more. Five thousand two hundred rides!
m16 T And that's how you read a model. One degree warmer, about one hundred and forty more rides.~
m17 N In Python, we make a model. Then we tell it to fit. Fit means, go and learn. And it prints the step, one hundred and forty, and the start, two thousand three hundred and ninety one. Then we run the practice exam. We miss by one thousand, two hundred and forty one.
m18 T Look inside that exam. The five piles gave five different marks. The best was about one thousand one hundred and fifty. The worst was about one thousand three hundred.
m19 R So if I only tested one pile, I could be lucky. Or unlucky!
m20 T That's why we take the average of all five.~
n1 N From one thousand five hundred and fifty three, down to one thousand two hundred and forty one.
n2 R She's smaller! The Miss is shrinking!
n3 T One clue, one line. That's simple linear regression. It's a good start. But many dots are still far from the line.~

= Same Temperature, More Rides
o1 R I found a mystery! Two September days, both at twenty degrees. One had four thousand four hundred rides. The other had seven thousand nine hundred!
o2 T Look at the years.
o3 R Twenty eleven. And twenty twelve. It's the second hill!
o4 T So we give the machine a second clue, the year. We write zero for twenty eleven, and one for twenty twelve.
o5 T And every clue gets its own price tag. The tag says how many rides that clue adds, or takes away.
o6 N The machine found these tags. We rounded them. Every day starts at one thousand four hundred. Every degree adds one hundred and forty. And the second year adds two thousand.~
o7 T Now write the bill for the first day. Twenty degrees, and the year is zero.
o8 R One thousand four hundred to start. Twenty degrees make two thousand eight hundred. And two thousand times zero is nothing.
o9 R Together, four thousand two hundred. The real number was four thousand four hundred. So close!
o10 T And the second day? Everything stays the same, but the year is one.
o11 R Now I add two thousand. Six thousand two hundred rides!
o12 T The real number was seven thousand nine hundred. So we're still too low.
o13 R But with only the temperature, I said five thousand two hundred. So this is much closer!~
o14 N This is multiple linear regression. Multiple only means more than one clue. And every clue has its own price tag, like a bill in a restaurant.
o15 T Let's add two more clues. The humidity, and the wind. What do you expect from the wind?
o16 R More wind, fewer rides. Nobody likes to cycle into a wall of air.
o17 T And the machine agrees. Every extra kilometre per hour of wind takes away about sixty rides. A minus on a tag only means, more of this, fewer rides.~
o18 N In Python, we only make the list of clues longer. With two clues, we miss by eight hundred and sixty eight. With four clues, eight hundred and twenty.
o19 R Four clues, and she's almost half her size!
o20 T One warning. A price tag is not a proof. It only says that two things move together in our data, when the other clues stay the same. The year never rented a bike. People did.~

= Words Become Switches
r1 T Next clue, the weather. In the file, it's a code. One means clear. Two means misty. And three means rain or snow.
r2 R Great, it's already a number! Just put it in!
r3 T Careful. What's three, compared with one?
r4 R Three times as much. So rain is... three times sunshine?
r5 T That's what the machine would believe! It would also believe that the jump from clear to mist is exactly as big as the jump from mist to rain.
r6 N But look at the real days. From clear to mist, we lose about eight hundred rides. From mist to rain, we lose more than two thousand two hundred. Those jumps aren't the same at all.~
r7 T So we use switches, like the light in your room. One switch for mist, and one switch for rain. On is one. Off is zero.
r8 R So a misty day is... mist on, rain off. One, zero.
r9 T Good. And a rainy day?
r10 R Mist off, rain on. Zero, one. But where's the switch for a clear day?
r11 T We don't need one. If both switches are off, it must be clear. So clear is our normal day. And each switch tells you how different it is from normal.
r12 N The same trick works for the seasons. Winter is the normal one. Spring, summer and autumn each get a switch. In books, this is called one hot encoding.~
r13 N In Python, we ask a question, and multiply the answer by one. True becomes one, and false becomes zero. Then we cut the data again. Same shuffle number, so the same days stay in the envelope.
r14 N Now we have eleven clues. And the miss falls from eight hundred and twenty, to six hundred and nine.~
r15 T And here are the price tags of the switches. Rain takes away about one thousand seven hundred rides.
r16 R And a holiday takes away about five hundred and fifty. People stay in bed!
r17 T Maybe. The tag tells you how much. It doesn't tell you why.
r18 R Six hundred and nine! I can't be stopped!~

= Too Good To Be True
t1 R Teacher! I found two more clues in the file, and now my model is perfect! It misses by zero!
t2 T Zero?
t3 R Zero! I'm a genius. Call the newspapers.
t4 T When a model is perfect, don't celebrate. Get suspicious. Which two clues?
t5 R They're called casual, and registered.
t6 T Let's see what they mean. Casual is the number of rides by visitors. Registered is the number of rides by members.
t7 R Yes! On the first day, three hundred and thirty one by visitors, and six hundred and fifty four by members.
t8 T Now add them up.
t9 R Nine hundred and eighty... five. Oh. That's the answer.
t10 T It's the answer, cut into two pieces. Your model didn't learn anything about bikes. It learned to add.
t11 R But it works!
t12 T Does it? It's six in the morning. You want to know how many rides there will be today. So tell me. How many visitors came today?
t13 R I don't know. Today hasn't happened yet!~
t14 N This is called data leakage. The answer leaked into the clues. It happens in real companies too. And it's dangerous, because it looks like success.
t15 T So for every clue, ask one question. Will I know this, at the moment when I have to guess?
t16 R The season, yes. A holiday, yes. The weather?
t17 T You have a forecast. It can be a little wrong, and then your guess gets a little worse. But you have it.
t18 R And the number of visitors, no. Goodbye, perfect model.~
t19 N In Python, you can check it yourself. The exam says zero. And casual plus registered is the count, on every single day. So we leave both of them out.~

= When Hotter Is Not Better
u1 T Take something out of your pocket. Remember the cloud of dots? It climbed, and then it stopped.
u2 R On the hottest days, people rode a little less.
u3 T But a straight line can't know that. A line that climbs, climbs forever. Thirty five degrees, more rides. Forty five degrees, even more.
u4 R And at sixty degrees, the whole city is cycling, while the tyres melt!
u5 T So we need a bend. One force that lifts you up, and one force that pulls you down later.
u6 T The lift is easy. Every degree adds rides. For the pull, we take the degrees, and multiply them by themselves. Ten times ten is one hundred. Twenty times twenty is four hundred. Thirty times thirty is nine hundred.
u7 R It starts small, and then it gets huge!
u8 T And that's what we want from a pull. Here are the machine's tags, rounded. The lift is two hundred and ninety for every degree. And the pull takes away six, times degrees times degrees.~
u9 R Ten degrees. The lift is two thousand nine hundred. The pull is six hundred. That leaves two thousand three hundred.
u10 R Twenty degrees. The lift is five thousand eight hundred. The pull is two thousand four hundred. That leaves three thousand four hundred. Still climbing!
u11 R Thirty degrees. The lift is eight thousand seven hundred. The pull is five thousand four hundred. That leaves three thousand three hundred. It went down!~
u12 N So the hill has a top. The machine puts it between twenty three and twenty four degrees. That's T-shirt weather, but you don't melt. Nobody told the machine. It found that in the data.
u13 T This is polynomial regression. It's a big name for a small trick. A clue times itself becomes an extra clue.~
u14 N In Python, it's one line. Temp times temp. And now, with twelve clues, we miss by five hundred and seventy one.
u15 R From one thousand five hundred and fifty three, to five hundred and seventy one!~

= The Robot Gets Greedy
v1 R I've been thinking. More clues always made me better. So let's use all of them!
v2 T All of what?
v3 R Everything! Every clue times itself! Every clue times every other clue! Temperature times summer! Humidity times wind times holiday!
v4 T You know, that's not a silly idea. Look at this. In winter, one extra degree brings about two hundred and sixteen more rides. In summer, one extra degree brings about two.
v5 R Two hundred?
v6 T No. Two. In winter, everybody waits for one warm day. In summer, every day is warm. So the temperature and the season work together.
v7 N When one clue changes what another clue means, we call it an interaction. And to show it to the machine, we multiply the two clues.~
v8 N So let's do what the robot wants. We take twelve clues, and we multiply them in every possible way, up to three at a time. That makes four hundred and fifty four clues.
v9 R Look! On my learning days, I only miss by three hundred and fifteen! That's my best score ever!
v10 T And on the practice exam?
v11 R Seven hundred and eighty. Wait. That's worse than before!
v12 T Three hundred and fifteen on the days you studied. Seven hundred and eighty on new days. What does that gap tell you?
v13 R I didn't learn. I memorised.~
v14 N This is called overfitting. Four hundred and fifty four clues, and fewer than five hundred days to learn from. So the machine finds a private excuse for almost every day. It was windy, on a misty holiday, in spring, so add three hundred. That's not a pattern. That's gossip.
v15 T Let's open the model, and look at the two biggest price tags.
v16 R Minus five hundred and seven thousand! And plus five hundred and one thousand! In a city with four thousand five hundred rides!
v17 T One giant pulls down, and the other giant pulls up. They almost cancel each other. But if you push one of them a little, the whole thing falls over.~
v18 N In Python, polynomial features makes all the combinations. The three means, up to three clues at a time. And here's our problem in two numbers. Practice, three hundred and fifteen. Exam, seven hundred and eighty.
v19 R The Miss is growing again!
v20 T Don't panic. We don't have to throw the idea away. We have to control it.~

= Ridge: Pay For Your Luggage
w1 R I'm going on holiday! And I packed four hundred and fifty four things!
w2 T You can bring them all. But read the sign. The fee is the weight, times itself.
w3 R So a bag of two kilos costs two times two. Four dollars. That's nothing! And my big bag has one hundred kilos.
w4 T One hundred times one hundred. Ten thousand dollars.
w5 R Ten thousand?! I don't need that many socks!~
xx1 T That's Ridge regression. Every price tag in the model is a bag, and the size of the number is its weight. Before, the machine only wanted small misses. Now it wants small misses, and a small fee.
xx2 R So a giant tag of five hundred thousand...
xx3 T Is suddenly terribly expensive. The machine only keeps a big number if it's really worth it.
xx4 N So the giants shrink. The small tags stay almost free. And the model stops memorising. With Ridge, nobody gets thrown out. Everybody just gets lighter.~
xx5 T But the fee must be fair. It only looks at the size of a number. And a tag gets bigger or smaller when you change the unit. So first, we put all the clues on the same scale.
xx6 T Take the temperature. A normal day has fifteen and a half degrees. And a typical day is about eight and a half away from that. So we call eight and a half, one step.
xx7 R Twenty four degrees is one step above normal. So I write plus one! And seven degrees is one step below. Minus one!
xx8 N Do that for every clue, and they all speak the same language. That's the job of the standard scaler.~
xx9 T Now, how strong should the fee be? It's a knob. And we never guess a knob. We test it.
xx10 N No fee at all, seven hundred and eighty. A tiny fee of one, six hundred and eleven. A fee of ten, five hundred and fifty three. One hundred, five hundred and fifteen. And one thousand? Six hundred and thirty four. Now the fee is too strong, and even the good clues get squashed.
xx11 R Not too loose, and not too tight. One hundred!~
xx12 N In Python, the fee is called alpha. We try five fees in a loop, and every one takes the same practice exam.
xx13 R Five hundred and fifteen! The same four hundred and fifty four clues, and now it's my best exam so far!~

= Lasso: Out With The Junk
y1 T But do we really need four hundred and fifty four clues? Look at this one. The year, times the wind.
y2 R What does that even mean?
y3 T Probably nothing. So we want a model that's brave enough to say, this clue doesn't help. Throw it out.~
z11 R Yee ha! Come here, year times wind!
z12 N This is the Lasso. It pulls the useless clues down to zero. Not small. Exactly zero. And a clue with a zero on its tag is out of the model.
z13 R Goodbye, wind times autumn!~
y4 R But Ridge has a fee too. Why can't Ridge throw things out?
y5 T Because of how it counts. Say that a junk clue gets a tiny tag. Zero point one. And by pure luck, it saves two cents of misses.
y6 T Ridge charges the number times itself.
y7 R Zero point one, times zero point one. That's only one cent. I save two, and I pay one. The junk stays!
y8 T Lasso charges just the number. Zero point one costs ten cents.
y9 R Save two, and pay ten? Get out!
y10 N That's the whole difference. For Ridge, a tiny number is almost free. For Lasso, even a tiny number has to earn its place.~
y11 N In Python, we change one word, and we test the knob again. The best fee here is twenty. And the miss is four hundred and ninety six.
y12 R And how many clues are left?
y13 T Eighty four.
y14 R Out of four hundred and fifty four? It threw out three hundred and seventy clues!
y15 N And it's better than with all of them. So more clues are not always better. Useful clues are better.
y16 R Four hundred and ninety six! We're under five hundred!~

= The Unlucky Twin
aa1 T There's one thing you must know about Lasso. We have twins in this data. The temperature, and the feels like temperature.
aa2 R They say almost the same thing.
aa3 T So let's try an experiment. We pick one hundred and twenty days by luck, train a model, and look at the twins' price tags. Then we pick another one hundred and twenty days, and do it again.~
aa4 N First, plain regression. In the first group, the temperature gets minus two thousand. And feels like gets plus two thousand eight hundred.
aa5 R Warm days are bad for bikes?!
aa6 N Now the second group. The temperature gets plus one thousand eight hundred. And feels like gets minus one thousand one hundred.
aa7 T Same city, same weather, and the opposite story. The machine can't tell the twins apart. So it plays one against the other.~
aa8 T Now Lasso. In the first group, the temperature gets zero, and feels like gets everything.
aa9 R Poor temperature. Fired!
aa10 T And in the second group, feels like gets zero, and the temperature gets everything.
aa11 R It fired the other one! That's not fair!
aa12 N And that's the danger. Read only the first model, and you'd say, temperature doesn't matter. But it does. It was only unlucky.~
bb1 T So we charge both fees at once. The Lasso fee throws out the junk. And the Ridge fee makes twins share.
bb2 R Why do they share?
bb3 T Because two small numbers are cheaper than a big one. Say the job is worth two. One twin takes it all. What does Ridge charge?
bb4 R Two times two. Four. And if they share, one times one, plus one times one. Only two! Sharing is cheaper!~
bb5 N This mix is called Elastic Net. In the first group, the twins get four hundred, and five hundred and seventy five. In the second group, four hundred and eighty six, and three hundred and fifty seven. Both twins keep their job, both times.~
bb6 N Here's that experiment in Python. Three models, two groups of days, and always the tags of the same two clues.
bb7 N And with all four hundred and fifty four clues, Elastic Net misses by five hundred and sixteen on our practice exam. The mix is called l one ratio. Zero point nine means, a lot of Lasso, and a little Ridge.
bb8 R So it isn't the winner?
bb9 T Not this time. No model wins every game. That's why we test them all.~

= Pick the Winner
cc1 T Here's everybody on one board. The same five piles, and the same exam.
cc2 N The lazy guesser, one thousand five hundred and fifty three. One clue, one thousand two hundred and forty one. Four clues, eight hundred and twenty. Eleven clues, six hundred and nine. And the bend, five hundred and seventy one.
cc3 N All the combinations without a fee, seven hundred and eighty. Elastic Net, five hundred and sixteen. Ridge, five hundred and fifteen. And Lasso, four hundred and ninety six.
cc4 R Lasso wins! Yee ha!~
cc5 T Now a question that people really argue about. The bend model has twelve clues. You can explain it to your boss in one minute. But it misses by seventy five rides more.
cc6 T Lasso is better. But it has eighty four strange clues, and nobody can explain them in one minute. So which one do you choose?
cc7 R The best one! Or... the one that I understand?
cc8 N There's no wrong answer. It depends on what a mistake costs, and who has to trust the model. Tell us in the comments which one you'd use.
cc9 T Today, we send Lasso to the final.~

= Open the Envelope
dd1 R Is it time? Can I open it? Please?
dd2 T First tell me. Why did we keep it closed?
dd3 R Because I used the practice exam to pick my model, and to turn my knobs. So that score might be a little lucky.
dd4 T Perfect answer. In this envelope, there are one hundred and forty seven days that no model has ever seen. Open it.~
dd5 N We guess every hidden day, and we compare. And the average miss is... four hundred and fifty five.
dd6 R Four hundred and fifty five! That's even better than in practice!
dd7 T A little better, yes. That part is luck. The important thing is that the two scores are close. So our model didn't memorise. It learned.~
dd8 T Here are all the hidden days. Further right means more real rides. Higher up means a bigger guess. And if a guess is perfect, the dot sits exactly on the line.
dd9 R Most of them are really close to the line!
dd10 N The lazy guesser misses these same days by one thousand seven hundred and twelve. So our model removed almost three quarters of the mistake.
dd11 T There's also a score called R squared. One is perfect. Zero means no better than the lazy guesser. And we got zero point eight nine.~
dd12 R Look at the Miss. She's so small. She's almost cute.
dd13 T Now say it in normal words, for the manager. A normal day has about four thousand five hundred rides. And on average, we're wrong by about one ride in ten.~

= Where Does It Fail?
ee1 T Most people stop here. Don't. Look at your worst mistakes. That's where you learn the most.
ee2 N Here are the three worst days from the envelope. And number one is the twenty ninth of October, twenty twelve. We guessed three thousand, seven hundred and sixty three. The truth was twenty two.
ee3 R The hurricane! That was me, at the start of the video!
ee4 T That was you. And now you can explain it. What did the machine know about that day?
ee5 R Thirteen degrees. Windy. Raining. A normal work day. So it said, not a great day. But it didn't say, stay at home!
ee6 T Because there's no clue called hurricane. And it had never seen a day like that. A model only knows the kind of days that it learned from.
ee7 N So don't bend the whole model to please one strange day. Make a rule for people. If there's a storm warning, don't ask the machine.~
ee8 T Now the third one. That was a public holiday. And there are only twenty one holidays in the whole file. So the machine had very few examples.
ee9 R Few examples, weak guesses.
ee10 T Exactly. A good project doesn't hide that. It says, here you can trust me, and here you can't.~

= The Time Trap
ff1 R So we're finished! We can use it tomorrow!
ff2 T One more honest test. Luck picked our hidden days. So a hidden Tuesday often sat between a Monday and a Wednesday that the machine had already seen.
ff3 R That's easy. It's like guessing a missing word, when I can read the rest of the sentence.
ff4 T Right. But tomorrow is different. Nobody has seen the day after tomorrow. So let's copy real life. Learn from the past, and guess the last three months.~
ff5 N In Python, we cut the table by date, and not by luck. The model learns from everything before October, twenty twelve. Then it guesses October, November and December. And now it misses by seven hundred and sixty seven.
ff6 R Not four hundred and fifty five?
ff7 T No. The future is harder than the middle. And this is the number that you should promise to your boss.
ff8 N It's still much better than the lazy guesser. He misses those same three months by one thousand seven hundred and fifty five. But now we know the honest number, before our customers find out.
ff9 T So remember this. If your job is to guess the future, then test on the future.~

= Put It to Work
gg1 T Now we can use it. The exams are over, so no day has to hide any more. For the final model, we let it learn from all seven hundred and thirty one days.
gg2 N Then we save it to a file. Tomorrow, you load that file, and you don't have to train again. And now we describe a day. Twenty two degrees, an autumn work day, dry, with a little wind. And the machine says, expect seven thousand, five hundred and eighty one rides.
gg3 R Call the whole team!
gg4 T Now change the forecast. The same day, but with rain, and very wet air.
gg5 R Four thousand, three hundred and ninety three. Half of the team can stay in bed!
gg6 N And that's the real product. Not a score. A better decision, every morning.~
gg7 R Let me try something. Sixty degrees!
gg8 T Robot, no.
gg9 R It says... minus fifteen thousand rides! People are bringing back bikes that they never took!
gg10 T The hottest day in our data had about thirty two degrees. After that, the machine has no idea. It just follows its curve off a cliff. So only ask about days like the ones it has seen.
gg11 N The same is true for time. This data ends in twenty twelve. And a model gets old, like milk. So a real team keeps giving it new days, and trains it again.~

= Your Turn
hh1 T Let's see what you remember. Try to answer before the robot does. You find a temperature of eight hundred degrees in your file.
hh2 R A broken number! Repair it!
hh3 T You find a day with almost no customers, and it was a big storm.
hh4 R Strange, but true. Keep it!
hh5 T Your model misses by zero.
hh6 R Suspicious! The answer is hiding in the clues!
hh7 T It's great on the learning days, and terrible on the exam.
hh8 R Overfitting! Charge a fee!
hh9 T You have hundreds of clues, and most of them look like junk.
hh10 R Lasso. Yee ha!
hh11 T Two clues say almost the same thing, and you want to keep both.
hh12 R Elastic Net! Nobody gets fired!~
kk1 N Here's the whole project on one board. Ask a question that has a number as the answer. Repair what's broken. Hide an envelope. Beat the lazy guesser. Add clues, one idea at a time. Control them with a fee. Open the envelope once. And study your worst mistakes.
kk2 T And it doesn't have to be bikes. These steps work for house prices, for electricity, for ice cream. For anything that you can count.~
kk3 N Now your homework. The file also knows the month, and the day of the week. Take the bend model with its twelve clues, and turn the months and the weekdays into switches. Can you beat five hundred and seventy one?
kk4 R I tried it. You can!
kk5 N Write your best number in the comments. But only the practice exam. No looking in the envelope!~
mm1 R My bike shop is open again! And today, I looked out of the window.
mm2 T And?
mm3 R Sunny! Twenty two degrees! I'm ready for seven thousand, five hundred and eighty one rides!
mm4 T I'm proud of you.
mm5 R Teacher? Am I conscious yet?
mm6 T Today, you checked your own mistakes. That's closer than most people get.~~
"""
# ---------------------------------------------------------------- the shorts: own opening, then rows from the lesson, then a takeaway
FULL = 'To build the whole project with us, watch the full video on The Code Artist!'
JOB = 'We want to guess how many bike rides a city makes in one day. '
SHORTS = {
 1: dict(title='Never Delete A Number Just Because It Looks Wrong', head='BROKEN OR TRUE?', start="""
x1 R Twenty two bike rides! In a city that makes four thousand five hundred a day!
x2 T Is that number broken, or is it true? Choose wrong, and your A I learns a lie.
x3 T These are real days of a city bike system. For every day, we know the weather, and the number of rides. And two numbers look very strange.""", use='c5 c6 d2 d3 d4 e6 e7 f1 f2 f3 f4 f5 f6 f7',
   swap={'c5': "First, the humidity. That's how much water is in the air. One day says zero percent. What would that mean?", 'd2': "But the same row in the file also says that it was raining.",
         'e6': "So let's repair it. Look at the neighbours. The day before, the humidity was seventy eight. The day after, it was sixty five.", 'f1': "Now the other one. Twenty two rides. A normal day has about four thousand five hundred."}, end="""
z1 R Broken? Repair it. Strange but true? Keep it!
z2 T Exactly. """ + FULL),
 2: dict(title='The Lazy AI That Might Beat Yours', head='THE LAZY AI', start="""
x1 R This A I never looks at anything. And it might still beat yours!
x2 T Meet the lazy guesser. Every real project needs him.
x3 T """ + JOB + """But first, how do we give marks to a guess?""", use='k5 k6 k7 k8 k9 l1 l2 l3 l4 l5 l6 m14 n1 n2',
   swap={'l1': "Now the lazy guesser. He never looks at the day. He always says the average, about four thousand six hundred.", 'l3': "We tested him on real days. And he misses by one thousand, five hundred and fifty three rides.",
         'm14': "So we train a real model. It only looks at the temperature. Start at two thousand four hundred rides, and add one hundred and forty for every degree."}, end="""
z1 R And what if my model misses by one thousand six hundred?
z2 T Then it learned nothing. The lazy guesser is better, and he's free.
z3 T So always build the lazy one first. """ + FULL),
 3: dict(title='Two Days Same Temperature 3500 More Rides', head='THE MISSING CLUE', start="""
x1 R Two days. Both at twenty degrees. But one had three thousand five hundred more bike rides!
x2 T One clue is missing. Let's find it.
x3 T These are two real September days, in the same city. One had four thousand four hundred rides. The other had seven thousand nine hundred.""", use='o2 o3 o4 o5 o6 o7 o8 o9 o10 o11 o12 o13 o14', swap={'o2': "The temperature is the same. But look at the years.", 'o3': "Twenty eleven. And twenty twelve!",
   'o4': "In the second year, many more people knew about the bikes. So we give the machine two clues. The temperature, and the year. Zero for twenty eleven, and one for twenty twelve."}, end="""
z1 R So a guess is just a bill. I can read a bill!
z2 T """ + FULL),
 4: dict(title='Why AI Thinks Rain Is Three Times Sunshine', head='RAIN = 3 x SUN ?', start="""
x1 R My A I thinks that rain is three times sunshine!
x2 T It isn't stupid. We told it so. Let me show you.
x3 T """ + JOB + """And the weather is a very good clue.""", use='r1 r2 r3 r4 r5 r6 r7 r8 r9 r10 r11 r12', swap={'r1': "In our file, the weather is a code. One means clear. Two means misty. And three means rain or snow."}, end="""
z1 R So words become switches. Click!
z2 T """ + FULL),
 5: dict(title='My AI Was Perfect And That Was The Problem', head='TOO GOOD TO BE TRUE', start="""
x1 R My A I is perfect! It misses by zero!
x2 T Then something is very wrong.
x3 T """ + JOB + """The machine learns from old days, and from clues about those days.""", use='t4 t5 t6 t7 t8 t9 t10 t11 t12 t13 t14 t15 t16 t17 t18', end="""
z1 R If it looks too good to be true, look for the leak.
z2 T """ + FULL),
 6: dict(title='Why Hotter Is Not Always Better For AI', head='TEACH AI TO BEND', start="""
x1 R My A I says that at sixty degrees, the whole city goes cycling!
x2 T Because it only thinks in straight lines. One small trick fixes that.
x3 T Every dot here is one real day. Further right is warmer. Higher up means more bike rides. The dots climb, and then they stop.""", use='u3 u5 u6 u7 u8 u9 u10 u11 u12 u13', end="""
z1 R A big scary name, and it's just degrees times degrees.
z2 T """ + FULL),
 7: dict(title='I Gave My AI 454 Clues And It Got Worse', head='454 CLUES, WORSE AI', start="""
x1 R I gave my A I four hundred and fifty four clues. And it got worse!
x2 T Because most of them are junk. Let's throw it out.
x3 T """ + JOB + """We had twelve clues, like the temperature and the rain. And the robot multiplied them in every possible way.""", use='v9 v10 v11 v12 v13 y5 y6 y7 y8 y9 y11 y12 y13 y14 y15',
   swap={'v11': "Seven hundred and eighty. Wait. That's worse than with the twelve clues alone!", 'y5': "So we charge a fee for every clue. Say that a junk clue gets a tiny price tag. Zero point one. And by pure luck, it saves two cents of misses.", 'y6': "One kind of fee is called Ridge. It charges the number times itself.", 'y8': "The other kind is called Lasso. It charges just the number. Zero point one costs ten cents.",
         'y11': "So we use Lasso. And now the miss on the exam is only four hundred and ninety six."}, end="""
z1 R More clues aren't better. Useful clues are better.
z2 T """ + FULL),
 8: dict(title='The Test That Makes Your AI Look Too Good', head='YOUR TEST IS LYING', start="""
x1 R My A I passed the test! Then it met the future, and it got much worse!
x2 T The test was too easy. And many people never notice.
x3 T """ + JOB + """The machine learned from old days. To test it, we hid some days, picked by luck. And it missed by only four hundred and fifty five rides.""", use='ff2 ff3 ff4 ff5 ff6 ff7 ff8 ff9', swap={'ff5': "So the machine learns from everything before October. Then it guesses October, November and December. And now it misses by seven hundred and sixty seven."}, end="""
z1 R So my first test asked about yesterday. And my job is tomorrow.
z2 T Exactly. """ + FULL),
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
    for i in s['use'].split(): r = by[i]; t = s.get('swap', {}).get(i, r[2]); mid.append((i, r[1], t, spoken(t) if spoken(t) != t else None, min(r[4], .6)))
    L = rows(s['start'], .25) + mid + rows(s['end'], .25); L[-1] = L[-1][:4] + (1.0,); return L
