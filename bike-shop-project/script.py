"""
script.py - every word.  One row per line:  id SPEAKER text     N narrator, T teacher, R robot, S the boss.  "= title" starts a chapter.  ~ = a longer pause.
PARTS says where each part happens: stage = the story scenes, note = the notebook, board = the chalkboard.
RULES: trouble first, then the picture, then a tiny sum, then the name. Every number comes from the real notebook (nb.json, numbers.json).
"""
SAY = {'day.csv': 'day dot c s v', 'A I': 'A.I.', 'scikit-learn': 'sigh kit learn', 'Colab': 'co lab', 'T-shirt': 'tee shirt', 'ElasticNet': 'elastic net'}
TEXT = """
h0 S Robot! How many bike rides today?
h1 R Three thousand, seven hundred and sixty three! Trust me, boss. Call the whole team!
h2 N Then the day happened.~
h3 R Twenty two. Twenty two rides. In the whole city!
h4 S Twenty two?! I paid the whole team to stand in the rain!
h5 T Robot. Did you look out of the window?
h6 R There's a window?~
i1 T That was a real day, in a real city. And in this video, you'll build the machine that made that guess. You'll also find out why it was so wrong.
i2 N You type the code with us, one small step at a time. And you don't need to know anything about machine learning.~

= The Boss Has A Problem
p1 T Here's the problem. The city has bikes on the street. Workers repair them, and bring them to the right places. So every morning, the boss decides how many workers he needs.
p4 S Easy. I call everybody. Every day!
p5 T Then on a quiet day, you pay people to stand around.
p6 S Fine! Then I call nobody!
p7 T Then on a busy day, the bikes are broken. And your customers walk home angry.
p8 S So I need one number, every morning. How many rides today?
p9 T And let's say that every wrong ride costs you one dollar. You expect one hundred rides, and only sixty come. How much do you lose?
p10 S Forty dollars! Every day! Robot, fix this!~
q1 T So we need to guess a number. And when a machine learns from examples to guess a number, that's called regression.
q3 T The examples are old days. We know what each day was like, and how many rides there were.
q4 T What the day was like, those are the clues. Was it warm? Was it raining? Was it a holiday?
q5 T And the number of rides is the answer.
q6 R Clues go in. A number comes out!
q7 T That's the whole project. You give it the clues of a new day, and it gives you the answer.~

= Open The Notebook
s1 N Time to code. We use a notebook. You write a little code, you run it, and the answer appears right below. The easy way is Google Colab. It runs in your browser, and you install nothing. The links are in the description.
a2 N The first step opens our file. Pandas is a tool for tables. And read csv reads the file. We call the table, days.
a2b R I want to see it! Day, dot, head. Run! Aaah! Red! I broke the computer!
a2c T You broke nothing. Everybody gets red errors, every day. Just read the last line.
a2d R Name day is not defined. Oh! I called it days. With an s!
a2e T One letter. That's most errors in the world. Now run it with the s.~
a3 N There we go. One row is one day. The date, the temperature, the humidity, that's how wet the air is. And c n t is the count. That's the number of rides.
a4 R The first of January. Nine hundred and eighty five rides!
a6 N And the shape says, seven hundred and thirty one days. That's two whole years, in Washington.~
a9 R Wait. The temperature is zero point three four. Zero point three four what?
b1 N The people who made this file squeezed the temperature. Minus eight degrees became zero. Thirty nine degrees became one.
b2 T So we stretch it again. From minus eight up to thirty nine is forty seven steps. So multiply by forty seven, and then take away eight.
b3 R Zero point three four, times forty seven. That's about sixteen. Take away eight. Eight degrees!
b4 T Eight degrees, on the first of January. Is that possible?
b5 R Yes. Cold, but possible!~
b7 N In the notebook, one line repairs the whole column. We do the same for feels like, for the humidity, and for the wind. And now the first days say eight, nine, and one degree.~

= Rain In The Desert
c3 T Real files have mistakes. And here's the easiest way to find them. Ask for the smallest and the biggest number in every column.
c4 R The smallest humidity is zero. And the smallest number of rides is twenty two!~
d1 R I'm in the middle of a desert. And even here, there's a little water in the air!
d2 N But our file says, humidity zero. And on the same day, it was raining.
d3 R The air was completely dry, while it rained on my head?
d4 T That can't be true. The sensor was broken.~
e5 R So we delete the day!
e6 T Only one number is broken. The rest of the day is fine. So let's repair it. Look at the neighbours. The day before, the humidity was seventy eight. The day after, it was sixty five.
e7 R So I go halfway between them. About seventy one!~
e1b N One more. Let's compare the temperature with feels like. We take one away from the other, and we ask for the biggest gap.
e2b N Seventeenth of August. Twenty six degrees. And it feels like zero.
e3 R In August? Did somebody leave a giant fridge open?
e10 N So we mark both broken numbers as missing. Then interpolate fills every hole, halfway between its neighbours.~
f1 T Now the last strange number. Twenty two rides. A normal day has about four thousand five hundred.
f2 R That's broken too! Repair it!
f3 T Careful. First, look at the date. Twenty ninth of October, twenty twelve. On that day, a hurricane hit the city.
f4 R So twenty two is... true?
f5 N It's true. The file even says who rode. Twenty members, and two visitors.
f6 R Two people visited the city, saw a hurricane, and said, let's rent a bike!
f7 T So here's the rule. A broken number is a mistake, so you repair it. A strange number can be the truth, so you keep it.~

= Two Hills And A Cloud
g1 T Now we look at all the days. From left to right, that's two years. Higher up means more rides.
g2 R It looks like two hills!
g3 T Why does it go up and down?
g4 R Summer and winter! Nobody wants to ride with a frozen nose.
g5 T And the second hill?
g6 R It's higher!
g7 N In the second year, more people knew about the bikes. Remember that. It becomes a very strong clue.~
g7b N Here's another picture, and it's only one line of code. Every dot is one day. The temperature, and the rides.
g8 T Further right means warmer. Higher up means more rides. What do you see?
g9 R A cloud. And it climbs. Warmer days, more rides!
g10 T Now look at the hottest days, on the far right.
g11 R There, it stops climbing!
g12 T Put that in your pocket. We'll need it later.~

= The Sealed Envelope
j1 T Imagine that you have an exam tomorrow. And tonight, I give you all the answers.
j2 R One hundred percent!
j3 T And would I know if you understood anything?
j4 R No. And please don't ask.
j5 T So we hide some days from the machine. One hundred and forty seven days go into an envelope, and we close it.
j6 T The machine learns from the other five hundred and eighty four days. And we open the envelope only once, at the very end.
j7 R Can I look just a little?
j8 T No.~
j9 N In the notebook, it's called train test split. Test size says that twenty percent goes into the envelope. And random state is the number of the shuffle. Use forty two, and you get the same days as we do.~

= The Boss Knows Better
l0 S I don't need your machine. I have a number! Four thousand six hundred. Every morning!
l0b R It's raining.
l0c S Four thousand six hundred!
l0d R It's Christmas.
l0e S Four thousand six hundred! My father said it too!~
k5 T Let's measure how good he is. You guess five thousand rides, and the real number is four thousand. How far off are you?
k6 R One thousand rides!
k7 T And if you guess three thousand?
k8 R Also one thousand. Too high or too low, a miss is a miss!
k9 T Right. And then we take the average of all the misses. That's our score. Smaller is better.~
l3 N We write this exam only once. It cuts our learning days into five piles. It learns from four piles, and tests itself on the last one. Then it swaps, until every pile was the test once. And the envelope stays closed.
l3b N Now the boss takes the exam. In the code, his name is Dummy Regressor. And he's wrong by one thousand, five hundred and fifty three rides.~
l3c R One dollar for every wrong ride. That's one thousand five hundred dollars! Every single day!
l4 T And this is the Miss. She eats the boss's money. When we get better, she gets thinner.
l5 R She's huge! And she's looking at me!~

= One Clue, One Line
m1 T Let's start with one clue. The temperature. We want one straight line through this cloud.
m2 T A line only needs two numbers. The start is your guess at zero degrees. The step is how many rides you add for every degree.
m4 T Let's practise on three real days. I rounded them for you. At ten degrees, three thousand eight hundred rides. At twenty degrees, four thousand four hundred. At thirty degrees, five thousand nine hundred.
m5 T First try. Start at one thousand, and add one hundred for every degree.
m6 R Ten degrees. I guess two thousand. I miss by one thousand eight hundred.
m7 R Twenty degrees. I guess three thousand. I miss by one thousand four hundred.
m8 R Thirty degrees. I guess four thousand. I miss by one thousand nine hundred. Ouch.
m9 T That's five thousand one hundred in total. All your guesses were too low. So what would you change?
m10 R Bigger steps! Two hundred for every degree!
m11 T Now your guesses are three thousand, five thousand, and seven thousand.
m12 R I miss by eight hundred, six hundred, and one thousand one hundred. That's two thousand five hundred. Less than half!
m13 N That's all learning is. Guess. Measure the miss. Change the numbers. The machine does the same job with all the days, and finds the best two numbers.~
m17 N In the notebook, we make a model, and we call it line. Then we tell it to fit. Fit means, go and learn. And it prints the start, two thousand three hundred and ninety one, and the step, one hundred and forty.
m14 T So start at about two thousand four hundred. And add one hundred and forty for every degree.
m15 R At twenty degrees... two thousand four hundred, plus twenty steps of one hundred and forty. That's two thousand eight hundred more. Five thousand two hundred rides!~
m17b N Now the exam. With only the temperature, we miss by one thousand, two hundred and forty one.~
n1 N From one thousand five hundred and fifty three, down to one thousand two hundred and forty one. The boss saves three hundred dollars a day.
n2 R The Miss is shrinking!
n3 T And you just learned simple linear regression. One clue, one line.~

= The Case Of The Two Septembers
o0 S Robot! Two days in September. Both at twenty degrees. But on the second day, we had three thousand five hundred more rides! Why?
o0b R I'm on the case, boss.~
o1 R Both at twenty degrees. One had four thousand four hundred rides. The other had seven thousand nine hundred!
o2 T Look at the years.
o3 R Twenty eleven. And twenty twelve. It's the second hill!
o4 T So we give the machine a second clue, the year. We write zero for twenty eleven, and one for twenty twelve.
o5 T And every clue gets its own price tag. The tag says how many rides that clue adds, or takes away.
o6 N The machine found these tags. We rounded them. Every day starts at one thousand four hundred. Every degree adds one hundred and forty. And the second year adds two thousand.~
o7 T Now write the bill for the first day. Twenty degrees, and the year is zero.
o8 R One thousand four hundred to start. Twenty degrees make two thousand eight hundred. And two thousand times zero is nothing.
o9 R Together, four thousand two hundred. The real number was four thousand four hundred. So close!
o10 T And the second day? Everything stays the same, but the year is one.
o11 R Now I add two thousand. Six thousand two hundred rides! With only the temperature, I said five thousand two hundred.
o12 T The real number was seven thousand nine hundred. So we're still too low, but much closer.~
o18 N In the notebook, we only make the list of clues longer. The temperature and the year, eight hundred and sixty eight.
o18b N And if we add the humidity and the wind, eight hundred and twenty.~
o19 R She's almost half her size!
o14 N This is called multiple linear regression. Multiple only means more than one clue. And every clue has its own price tag, like a bill in a restaurant.~

= Three Times Sunshine
r0 R Boss! Great news! It's raining!
r0b S Why is that great?
r0c R Sunshine is one. Rain is three. So rain is three times sunshine!
r0d S You're fired.~
r1 T Here's what happened. In the file, the weather is a code. One means clear. Two means misty. And three means rain or snow.
r5 T And a machine believes numbers. It thinks that rain is three times sunshine. And that mist is exactly in the middle.
r6 N But look at the real days. From clear to mist, we lose about eight hundred rides. From mist to rain, we lose more than two thousand two hundred. That's not the same jump at all.~
r7 T So we use switches, like the light in your room. One switch for mist, and one switch for rain. On is one. Off is zero.
r8 R So a misty day is... mist on, rain off. One, zero.
r9 T Good. And a rainy day?
r10 R Mist off, rain on. Zero, one. But where's the switch for a clear day?
r11 T We don't need one. If both switches are off, it must be clear. So clear is our normal day.~
r13 N In the notebook, we ask a question, and multiply the answer by one. Is it misty? True becomes one, and false becomes zero. We do the same for the rain, and for the seasons. Then we cut the table again, with the same shuffle.
r14 N Now we have eleven clues. And the miss falls to six hundred and nine.~
r15 T And here are the new price tags. Rain takes away about one thousand seven hundred rides.
r16 R And a holiday takes away about five hundred and fifty. People stay in bed!
r12 N In books, these switches are called one hot encoding.~
r18 R Six hundred and nine! Boss, am I still fired?~

= Too Good To Be True
t1 R Boss! I found two more clues in the file. And now my miss is zero! I'm perfect!
t1b S Zero?! You're a genius! I'll call the newspapers!
t1c T Put the phone down.~
t2 N Let's check. Two clues, casual and registered. And the exam really says zero.
t4 T When a model is perfect, don't celebrate. Look at the clues. Which two did you use?
t5 R They're called casual, and registered.
t6 T Casual is the number of rides by visitors. Registered is the number of rides by members.
t7 R On the first day, three hundred and thirty one by visitors, and six hundred and fifty four by members.
t8 T Now add them up.
t9 R Nine hundred and eighty... five. Oh. That's the answer.
t10 T It's the answer, cut into two pieces. Your model didn't learn anything about bikes. It learned to add.~
t12 T And it's six in the morning. The boss wants a number for today. So tell me. How many visitors came today?
t13 R I don't know. Today hasn't happened yet!
t14 N This is called data leakage. The answer leaked into the clues.
t15 T So for every clue, ask one question. Will I know this, at the moment when I have to guess?
t16 R The season, yes. The weather, yes, I have a forecast.
t18 R And the number of visitors, no. Goodbye, perfect model.~

= Sixty Degrees
u0 R Boss! My line says, hotter is always better. At sixty degrees, we'll have ten thousand rides!
u0b S At sixty degrees, the bikes melt! And so do I!~
u1 T Take something out of your pocket. Remember the cloud of dots? It climbed, and then it stopped.
u3 T But a straight line can't know that. A line that climbs, climbs forever.
u5 T So we need a bend. One force that lifts you up, and one force that pulls you down later.
u6 T The lift is easy. Every degree adds rides. For the pull, we take the degrees, and multiply them by themselves. Ten times ten is one hundred. Twenty times twenty is four hundred. Thirty times thirty is nine hundred.
u7 R It starts small, and then it gets huge!
u8 T Here are the machine's tags, rounded. The lift is two hundred and ninety for every degree. And the pull takes away six, times degrees times degrees.~
u9 R Ten degrees. The lift is two thousand nine hundred. The pull is six hundred. That leaves two thousand three hundred.
u10 R Twenty degrees. The lift is five thousand eight hundred. The pull is two thousand four hundred. That leaves three thousand four hundred. Still climbing!
u11 R Thirty degrees. The lift is eight thousand seven hundred. The pull is five thousand four hundred. That leaves three thousand three hundred. It went down!~
u12 N So the hill has a top. The machine puts it between twenty three and twenty four degrees. That's T-shirt weather, but you don't melt. Nobody told the machine. It found that in the data.
u13 T This is polynomial regression. It's a big name for a small trick. A clue times itself becomes an extra clue.~
u14 N In the notebook, it's one line. Temp times temp. And the exam says, five hundred and seventy one.~
u15 R From one thousand five hundred and fifty three, to five hundred and seventy one!~

= The Robot Gets Greedy
v1 R I've been thinking. More clues always made me better. So let's use all of them!
v2 T All of what?
v3 R Everything! Every clue times itself! Every clue times every other clue! Temperature times summer! Humidity times wind times holiday!
v8 N Okay, let's do what the robot wants. We take twelve clues, and we multiply them in every possible way, up to three at a time. That makes four hundred and fifty four clues.~
v18 N This cell is long, so pause if you need to. Mix puts all the clues on the same scale, and then multiplies them with each other. Every is our list of twelve clues. And at the end, we count the miss on the days that he studied.
v9n R Three hundred and fifteen! That's my best score ever!
v10n T And on the practice exam?
v11n N Seven hundred and eighty.~
v12 T Three hundred and fifteen on the days you studied. Seven hundred and eighty on new days. What does that gap tell you?
v13 R I didn't learn. I memorised.
v14 N This is called overfitting. With so many clues, the machine finds a private excuse for every day. It was windy, on a misty holiday, in spring, so add three hundred. That's not a pattern. That's gossip.~
v15 T Let's open the model, and look at the two biggest price tags.
v16 R Minus five hundred and seven thousand! And plus five hundred and one thousand! In a city with four thousand five hundred rides!
v17 T One giant pulls down, and the other giant pulls up. They almost cancel each other. But push one a little, and the whole thing falls over.~

= Pay For Your Luggage
w1 R I'm going on holiday! And I packed four hundred and fifty four things!
w2 S Read the sign, my friend. The fee is the weight, times itself.
w3 R So a bag of two kilos costs two times two. Four dollars. That's nothing!
w4 S And this one has one hundred kilos. One hundred times one hundred. Ten thousand dollars!
w5 R Ten thousand?! I don't need that many socks!~
xx1 T That's Ridge regression. Every price tag in the model is a bag. Before, the machine only wanted small misses. Now it wants small misses, and a small fee.
xx3 T So the machine only keeps a big number if it's really worth it.
xx4 N The giants shrink. The small tags stay almost free. And with Ridge, nobody gets thrown out. Everybody just gets lighter.~
xx9 T But how strong should the fee be? It's a knob. And we never guess a knob. We test it.
xx12 N In the notebook, we try four fees in a loop. A fee of one, six hundred and eleven. Ten, five hundred and fifty three. One hundred, five hundred and fifteen. And one thousand? Six hundred and thirty four. That's too strong. Now even the good clues get squashed.
xx13 R Five hundred and fifteen! The same four hundred and fifty four clues, and now it's my best exam so far!~

= Out With The Junk
y1 T But do we really need four hundred and fifty four clues? Look at this one. The year, times the wind.
y2 R What does that even mean?~
z11 R Yee ha! Come here, year times wind!
z12 N This is the Lasso. It pulls the useless clues down to zero. Not small. Exactly zero. And a clue with a zero on its tag is out of the model.
z13 R Goodbye, wind times autumn!~
y4 R But Ridge has a fee too. Why can't Ridge throw things out?
y5 T Because of how it counts. Say that a junk clue gets a tiny tag. Zero point one. And by pure luck, it saves two cents.
y6 T Ridge charges the number times itself.
y7 R Zero point one, times zero point one. That's only one cent. I save two, and I pay one. The junk stays!
y8 T Lasso charges just the number. Zero point one costs ten cents.
y9 R Save two, and pay ten? Get out!~
y11 N In the notebook, we only change one word. Ridge becomes Lasso. And the miss is four hundred and ninety six.
y12 R And how many clues are left?
y13n N Eighty four.~
y14 R Out of four hundred and fifty four? It threw out three hundred and seventy clues!
y15 N And it's better than with all of them. So more clues are not always better. Useful clues are better.~

= The Unlucky Twin
aa1 T One thing you must know about Lasso. We have twins in this data. The temperature, and the feels like temperature. They say almost the same thing.
aa3 T So let's try something. We train Lasso on one group of days. And then on another group.
aa8 T In the first group, the temperature gets zero, and feels like gets everything.
aa9 R Poor temperature. Fired!
aa10 T And in the second group, feels like gets zero, and the temperature gets everything.
aa11 R It fired the other one! That's not fair!
aa12 N So be careful. A zero from Lasso doesn't mean that a clue is useless. Maybe it only had a twin.~
bb1 T If you want to keep both twins, you charge both fees at once. The Lasso fee throws out the junk. And the Ridge fee makes the twins share.
bb3 T Because two small numbers are cheaper than a big one. Say the job is worth two. One twin takes it all. What does Ridge charge?
bb4 R Two times two. Four. And if they share, one times one, plus one times one. Only two! Sharing is cheaper!~
bb7 N This mix is called Elastic Net. And on our exam, it misses by five hundred and sixteen.
bb8 R So it isn't the winner?
bb9 T Not this time. No model wins every game. That's why we test them all.~

= Open The Envelope
cc1 T So here's everybody on one board.
cc2 N The lazy boss, one thousand five hundred and fifty three. One clue, one thousand two hundred and forty one. Four clues, eight hundred and twenty. Eleven clues, six hundred and nine. And the bend, five hundred and seventy one.
cc3 N All the combinations without a fee, seven hundred and eighty. Elastic Net, five hundred and sixteen. Ridge, five hundred and fifteen. And Lasso, four hundred and ninety six.
cc4 R Lasso wins! Yee ha!~
dd1 R Is it time? Can I open it? Please?
dd2 T First tell me. Why did we keep it closed?
dd3 R Because I tried many models, and I picked the best one. So maybe I was a little lucky.
dd4 T Perfect answer. In this envelope, there are one hundred and forty seven days that no model has ever seen. Open it.~
dd5 N We guess every hidden day, and we compare. And the average miss is... four hundred and fifty five.
dd6 R Four hundred and fifty five! It didn't memorise. It learned!~
dd8 T Here are all the hidden days. Further right means more real rides. Higher up means a bigger guess. And if a guess is perfect, the dot sits exactly on the line.
dd9 R Most of them are really close to the line!
dd10 N On these days, the lazy boss loses one thousand seven hundred and twelve dollars a day. And our model, only four hundred and fifty five.
dd11 T There's also a score called R squared. One is perfect. Zero means no better than the lazy boss. And we got zero point eight nine.
dd12 R Look at the Miss. She's so small. She's almost cute.~

= Back To The Storm
ee1 T Most people stop here. Don't. Look at your worst mistakes. That's where you learn the most.
ee2 N Here are the three worst days from the envelope. And number one is the twenty ninth of October, twenty twelve. We guessed three thousand, seven hundred and sixty three. The truth was twenty two.~
ee3 R The hurricane! That was me, at the start of the video!
ee3b S I remember. I'm still wet.
ee4 T And now you can explain it. What did the machine know about that day?
ee5 R Thirteen degrees. Windy. Raining. A normal work day.
ee6 T Right. There's no clue called hurricane. And it had never seen a day like that. A model only knows the kind of days that it learned from.
ee7 S So if there's a storm warning, I don't ask the robot. I look out of the window!~

= The Time Trap
ff0 S So we're finished! I can use it tomorrow!
ff0b T One more honest test, boss.~
ff2 T Luck picked our hidden days. So a hidden Tuesday often sat between a Monday and a Wednesday that the machine had already seen.
ff3 R That's easy. It's like guessing a missing word, when I can read the rest of the sentence.
ff4 T Right. But tomorrow is different. Nobody has seen the day after tomorrow. So let's copy real life. Learn from the past, and guess the last three months.~
ff5 N In the notebook, we cut the table by date, and not by luck. The past is everything before October. And the future is the last ninety two days. Now it misses by seven hundred and sixty seven.~
ff6 R Not four hundred and fifty five?
ff7 T No. The future is harder than the middle. And this is the number that you should promise to your boss.
ff8 N It's still much better than his own number. With four thousand six hundred every day, he loses more than sixteen hundred dollars a day, in those same three months.
ff9 T So remember this. If your job is to guess the future, then test on the future.~

= Put It To Work
gg1 N The exams are over. So now the model learns from all seven hundred and thirty one days. Then we describe tomorrow. Twenty two degrees, dry, an autumn work day. And it says, expect seven thousand, five hundred and eighty one rides.
gg2 N And we save the model in a file. Tomorrow, you open it, and it still knows everything.~
gg3 S Call the whole team!
gg4 T Now the same day, but with rain, and very wet air.
gg5 R Four thousand, three hundred and ninety three rides!
gg6 S Then half of the team can stay in bed. That saves me real money!~
gg7 R Let me try something. Sixty degrees!
gg8 T Robot, no.
gg9 R It says... minus fifteen thousand rides! People are bringing back bikes that they never took!
gg10 T The hottest day in our data had about thirty two degrees. After that, the machine has no idea. So only ask about days like the ones it has seen.~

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
kk2 T And it doesn't have to be bikes. These steps work for house prices, for electricity, for ice cream. For anything that you can count.
kk3 N Now your homework. The file also knows the month, and the day of the week. Take the bend model, and turn the months and the weekdays into switches. Can you beat five hundred and seventy one? Write your number in the comments.~
mm1 S Robot! How many bike rides today?
mm2 R One moment, boss. I'm looking out of the window.~
mm3 R Sunny! Twenty two degrees! Seven thousand, five hundred and eighty one rides!
mm4 S And if you're wrong?
mm5 R Then it's because of the things I've never seen. But now I know how wrong I usually am.
mm6 T That's a real data scientist.
mm7 R Teacher? Am I conscious yet?
mm8 S He's still not getting a raise.~~
"""
PARTS = dict(h0='stage', i1='board', i2='board', p1='stage', q1='board', s1='note', b1='board', b7='note', d1='stage', e5='board', e1b='note', f1='board', g7b='note', g8='board', j9='note', l0='stage', k5='board', l3='note', l3c='board', m17='note', m14='board', m17b='note', n1='board', o0='stage', o1='board', o18='note', o19='board', r0='stage', r1='board', r13='note', r15='board', t1='stage', t2='note', t4='board', u0='stage', u1='board', u14='note', u15='board',
  v18='note', v12='board', w1='stage', xx1='board', xx12='note', y1='board', z11='stage', y4='board', y11='note', y14='board', bb7='note', cc1='board', dd5='note', dd8='board', ee1='note', ee3='stage', ff0='stage', ff2='board', ff5='note', ff7='board', gg1='note', gg3='stage', gg7='board', mm1='stage')
# ---------------------------------------------------------------- the shorts: each one is a small story of its own, with ONE idea
MORE = 'To build this machine with us, watch the full project on The Code Artist!'
SHORTS = {
 1: dict(title='22 Rides Today Should We Delete This Day', head='BROKEN OR TRUE?', start="""
x1 R Yesterday, our bike shop had more than four thousand rides. Today... twenty two!
x2 S That's a mistake in the file! Delete it!
x3 T Stop! Never delete a number, only because you don't like it. Let's play detective.""", use='f3 f4 f5 f6', swap={'f3': "First, look at the date. Twenty ninth of October, twenty twelve. On that day, a hurricane hit the city."}, board="""
y1 T So that number is strange, but it's true. It stays. Now look at another day. The humidity is zero. That means, no water in the air. But on the same day, it was raining!
y2 R Dry air, and rain? That's impossible!
y3 T So that one is a mistake. The sensor was broken. And we repair it. The day before was seventy eight. The day after was sixty five. So we go halfway. About seventy one.""", end="""
z1 R Impossible? Repair it. Strange, but true? Keep it!
z2 S And tomorrow, I look out of the window.
z3 T A strange number like that is called an outlier. """ + MORE),
 2: dict(title='My Boss Says The Same Number Every Day', head='BEAT THE BOSS', start="""
x1 S How many bikes do we need today? Four thousand six hundred! Like every day!
x2 R Boss, it's raining. I have an A I that can guess it.
x3 S Four thousand six hundred! I don't need your A I!""", use='k5 k6 k7 k8 k9', swap={'k5': "Then let's have a contest. But first, how do we give marks? You guess five thousand rides, and the real number is four thousand. How far off are you?"}, board="""
y1 T Now the boss. On real days, he's wrong by one thousand five hundred and fifty three rides. And the robot's A I looks at the temperature. It's wrong by one thousand two hundred and forty one.
y2 R I win! But... not by much.
y3 T And that's why we need the boss. Without him, you'd think that your A I is great.""", end="""
z1 S So I'm useful?
z2 R You're the number to beat, boss.
z3 T The lazy guess always comes first. It's called a baseline. """ + MORE),
 3: dict(title='Two Days Same Temperature 3500 More Rides', head='THE MISSING CLUE', start="""
x1 S Two days in September. Both at twenty degrees. But on the second day, we had three thousand five hundred more bike rides! Why?
x2 R I'm on the case, boss.
x3 T The robot's A I guesses the number of rides in a day. But it only looks at the temperature. So it can't see a difference. One clue is missing.""", use='o2 o3 o4 o5 o6 o7 o8 o9 o10 o11 o12', swap={'o2': "Detective, look at the years.", 'o3': "Twenty eleven. And twenty twelve!", 'o4': "In the second year, many more people knew about the bikes. So we add a second clue, the year. We write zero for twenty eleven, and one for twenty twelve."}, board='', end="""
z1 R Case closed! A guess is just a bill. Every clue has a price tag, and you add them up.
z2 S Do I have to pay that bill?
z3 T When a model uses more than one clue, it's called multiple regression. """ + MORE),
 4: dict(title='My AI Thinks Rain Is 3 Times Sunshine', head='RAIN = 3 SUNS?', start="""
x1 R Boss! Great news! It's raining! My A I says that rain is three times sunshine!
x2 S You're fired.
x3 T Wait, boss. It isn't his fault. Look at what we gave him.""", use='r1 r5 r6 r7 r8 r9 r10 r11', swap={'r1': "His A I guesses how many people ride a bike. And in the file, the weather is a code. One means clear. Two means misty. And three means rain."}, board='', end="""
z1 R So words become switches. Click! Boss, am I still fired?
z2 S Ask me when it stops raining.
z3 T In books, this trick is called one hot encoding. """ + MORE),
 5: dict(title='My AI Was Never Wrong And That Was The Problem', head='TOO GOOD TO BE TRUE', start="""
x1 R Boss! My A I guesses how many bike rides we get. And it's never wrong! Not by a single ride!
x2 S You're a genius! I'll call the newspapers!
x3 T Put the phone down. Nothing is perfect. Something is wrong here.""", use='t4 t5 t6 t7 t8 t9 t10 t12 t13', swap={'t4': "When an A I is perfect, don't celebrate. Robot, it learns from clues about every day. Which clues did you give it?"}, board='', end="""
z1 S Hello? Newspaper? Forget it.
z2 R So before I use a clue, I ask. Will I know this, when I have to guess?
z3 T When the answer hides in the clues, it's called data leakage. """ + MORE),
 6: dict(title='At 60 Degrees My AI Expects 10000 Bikes', head='TEACH AI TO BEND', start="""
x1 R Boss! At sixty degrees, we'll have more than ten thousand bike rides!
x2 S At sixty degrees, the bikes melt! And so do I!
x3 T His A I only knows straight lines. Let me show you.""", use='u3 u5 u6 u7 u8 u9 u10 u11', swap={'u3': "Every dot is one real day. Warmer days have more rides. But on the hottest days, it stops. And a straight line can't know that. A line that climbs, climbs forever."}, board='', end="""
z1 S So when do I sell the most?
z2 R At about twenty three degrees. T-shirt weather, and nobody melts!
z3 T A clue, times itself, makes a line bend. That's polynomial regression. """ + MORE),
 7: dict(title='I Threw Out 370 Clues And My AI Got Better', head='454 CLUES, 1 AI', start="""
x1 R I'm going on holiday! I packed four hundred and fifty four things!
x2 S Everything has to pay, my friend. Even the socks.
x3 T The robot's A I has the same problem. Four hundred and fifty four clues, to guess how many bikes people ride. And most of them are junk.""", use='', swap={}, board="""
y1 T Look at this clue. The year, times the wind.
y2 R What does that even mean?
y3 T Probably nothing. But by pure luck, it saves two cents. So let's say, every clue has to pay rent. And this one costs ten cents.
y4 R Save two, and pay ten? Get out!
y5 T Do that with every clue. Three hundred and seventy are thrown out. Only eighty four stay.
y6 N And now the A I is better. On new days, it was wrong by seven hundred and eighty rides. Now it's wrong by only four hundred and ninety six.""", end="""
z1 S And what's in the suitcase now?
z2 R A toothbrush. And one sock.
z3 T Throwing out useless clues like this is called Lasso. """ + MORE),
 8: dict(title='My AI Passed The Test Then It Met Tomorrow', head='THE TEST WAS TOO EASY', start="""
x1 S Robot! In the test, your A I was wrong by four hundred and fifty five rides. In real life, it's seven hundred and sixty seven! You lied to me!
x2 R I didn't! I passed the test!
x3 T He did. But the test was too easy. Look at how we made it.""", use='ff2 ff3 ff4', swap={'ff2': "We hid some days, picked by luck, and the A I had to guess them. But then, a hidden Tuesday sits between a Monday and a Wednesday that it has already seen.", 'ff4': "Right. But nobody has seen the day after tomorrow. So a fair test looks like real life. Learn from the past, and guess the last three months."}, board="""
y1 T And then we get seven hundred and sixty seven. That's worse. But it's honest.""", end="""
z1 R So my first test asked about yesterday. But my job is tomorrow.
z2 S Next time, tell me the honest number first!
z3 T If your job is to guess the future, test on the future. """ + MORE),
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
