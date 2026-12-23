# Full script

## LESSON: My AI Expected 3763 Rides And Got 22 - Full Beginner Project
- **Boss** (h0): Robot! How many bike rides today?
- **Robot** (h1): Three thousand, seven hundred and sixty three! Trust me, boss. Call the whole team!
- **Narrator** (h2): Then the day happened.
- **Robot** (h3): Twenty two. Twenty two rides. In the whole city!
- **Boss** (h4): Twenty two?! I paid the whole team to stand in the rain!
- **Teacher** (h5): Robot. Did you look out of the window?
- **Robot** (h6): There's a window?
- **Teacher** (i1): That was a real day, in a real city. And in this video, you'll build the machine that made that guess. You'll also find out why it was so wrong.
- **Narrator** (i2): You type the code with us, one small step at a time. And you don't need to know anything about machine learning.

### The Boss Has A Problem
- **Teacher** (p1): Here's the problem. The city has bikes on the street. Workers repair them, and bring them to the right places. So every morning, the boss decides how many workers he needs.
- **Boss** (p4): Easy. I call everybody. Every day!
- **Teacher** (p5): Then on a quiet day, you pay people to stand around.
- **Boss** (p6): Fine! Then I call nobody!
- **Teacher** (p7): Then on a busy day, the bikes are broken. And your customers walk home angry.
- **Boss** (p8): So I need one number, every morning. How many rides today?
- **Teacher** (p9): And let's say that every wrong ride costs you one dollar. You expect one hundred rides, and only sixty come. How much do you lose?
- **Boss** (p10): Forty dollars! Every day! Robot, fix this!
- **Teacher** (q1): So we need to guess a number. And when a machine learns from examples to guess a number, that's called regression.
- **Teacher** (q3): The examples are old days. We know what each day was like, and how many rides there were.
- **Teacher** (q4): What the day was like, those are the clues. Was it warm? Was it raining? Was it a holiday?
- **Teacher** (q5): And the number of rides is the answer.
- **Robot** (q6): Clues go in. A number comes out!
- **Teacher** (q7): That's the whole project. You give it the clues of a new day, and it gives you the answer.

### Open The Notebook
- **Narrator** (s1): Time to code. We use a notebook. You write a little code, you run it, and the answer appears right below. The easy way is Google Colab. It runs in your browser, and you install nothing. The links are in the description.
- **Narrator** (a2): The first step opens our file. Pandas is a tool for tables. And read csv reads the file. We call the table, days.
- **Robot** (a2b): I want to see it! Day, dot, head. Run! Aaah! Red! I broke the computer!
- **Teacher** (a2c): You broke nothing. Everybody gets red errors, every day. Just read the last line.
- **Robot** (a2d): Name day is not defined. Oh! I called it days. With an s!
- **Teacher** (a2e): One letter. That's most errors in the world. Now run it with the s.
- **Narrator** (a3): There we go. One row is one day. The date, the temperature, the humidity, that's how wet the air is. And c n t is the count. That's the number of rides.
- **Robot** (a4): The first of January. Nine hundred and eighty five rides!
- **Narrator** (a6): And the shape says, seven hundred and thirty one days. That's two whole years, in Washington.
- **Robot** (a9): Wait. The temperature is zero point three four. Zero point three four what?
- **Narrator** (b1): The people who made this file squeezed the temperature. Minus eight degrees became zero. Thirty nine degrees became one.
- **Teacher** (b2): So we stretch it again. From minus eight up to thirty nine is forty seven steps. So multiply by forty seven, and then take away eight.
- **Robot** (b3): Zero point three four, times forty seven. That's about sixteen. Take away eight. Eight degrees!
- **Teacher** (b4): Eight degrees, on the first of January. Is that possible?
- **Robot** (b5): Yes. Cold, but possible!
- **Narrator** (b7): In the notebook, one line repairs the whole column. We do the same for feels like, for the humidity, and for the wind. And now the first days say eight, nine, and one degree.

### Rain In The Desert
- **Teacher** (c3): Real files have mistakes. And here's the easiest way to find them. Ask for the smallest and the biggest number in every column.
- **Robot** (c4): The smallest humidity is zero. And the smallest number of rides is twenty two!
- **Robot** (d1): I'm in the middle of a desert. And even here, there's a little water in the air!
- **Narrator** (d2): But our file says, humidity zero. And on the same day, it was raining.
- **Robot** (d3): The air was completely dry, while it rained on my head?
- **Teacher** (d4): That can't be true. The sensor was broken.
- **Robot** (e5): So we delete the day!
- **Teacher** (e6): Only one number is broken. The rest of the day is fine. So let's repair it. Look at the neighbours. The day before, the humidity was seventy eight. The day after, it was sixty five.
- **Robot** (e7): So I go halfway between them. About seventy one!
- **Narrator** (e1b): One more. Let's compare the temperature with feels like. We take one away from the other, and we ask for the biggest gap.
- **Narrator** (e2b): Seventeenth of August. Twenty six degrees. And it feels like zero.
- **Robot** (e3): In August? Did somebody leave a giant fridge open?
- **Narrator** (e10): So we mark both broken numbers as missing. Then interpolate fills every hole, halfway between its neighbours.
- **Teacher** (f1): Now the last strange number. Twenty two rides. A normal day has about four thousand five hundred.
- **Robot** (f2): That's broken too! Repair it!
- **Teacher** (f3): Careful. First, look at the date. Twenty ninth of October, twenty twelve. On that day, a hurricane hit the city.
- **Robot** (f4): So twenty two is... true?
- **Narrator** (f5): It's true. The file even says who rode. Twenty members, and two visitors.
- **Robot** (f6): Two people visited the city, saw a hurricane, and said, let's rent a bike!
- **Teacher** (f7): So here's the rule. A broken number is a mistake, so you repair it. A strange number can be the truth, so you keep it.

### Two Hills And A Cloud
- **Teacher** (g1): Now we look at all the days. From left to right, that's two years. Higher up means more rides.
- **Robot** (g2): It looks like two hills!
- **Teacher** (g3): Why does it go up and down?
- **Robot** (g4): Summer and winter! Nobody wants to ride with a frozen nose.
- **Teacher** (g5): And the second hill?
- **Robot** (g6): It's higher!
- **Narrator** (g7): In the second year, more people knew about the bikes. Remember that. It becomes a very strong clue.
- **Narrator** (g7b): Here's another picture, and it's only one line of code. Every dot is one day. The temperature, and the rides.
- **Teacher** (g8): Further right means warmer. Higher up means more rides. What do you see?
- **Robot** (g9): A cloud. And it climbs. Warmer days, more rides!
- **Teacher** (g10): Now look at the hottest days, on the far right.
- **Robot** (g11): There, it stops climbing!
- **Teacher** (g12): Put that in your pocket. We'll need it later.

### The Sealed Envelope
- **Teacher** (j1): Imagine that you have an exam tomorrow. And tonight, I give you all the answers.
- **Robot** (j2): One hundred percent!
- **Teacher** (j3): And would I know if you understood anything?
- **Robot** (j4): No. And please don't ask.
- **Teacher** (j5): So we hide some days from the machine. One hundred and forty seven days go into an envelope, and we close it.
- **Teacher** (j6): The machine learns from the other five hundred and eighty four days. And we open the envelope only once, at the very end.
- **Robot** (j7): Can I look just a little?
- **Teacher** (j8): No.
- **Narrator** (j9): In the notebook, it's called train test split. Test size says that twenty percent goes into the envelope. And random state is the number of the shuffle. Use forty two, and you get the same days as we do.

### The Boss Knows Better
- **Boss** (l0): I don't need your machine. I have a number! Four thousand six hundred. Every morning!
- **Robot** (l0b): It's raining.
- **Boss** (l0c): Four thousand six hundred!
- **Robot** (l0d): It's Christmas.
- **Boss** (l0e): Four thousand six hundred! My father said it too!
- **Teacher** (k5): Let's measure how good he is. You guess five thousand rides, and the real number is four thousand. How far off are you?
- **Robot** (k6): One thousand rides!
- **Teacher** (k7): And if you guess three thousand?
- **Robot** (k8): Also one thousand. Too high or too low, a miss is a miss!
- **Teacher** (k9): Right. And then we take the average of all the misses. That's our score. Smaller is better.
- **Narrator** (l3): We write this exam only once. It cuts our learning days into five piles. It learns from four piles, and tests itself on the last one. Then it swaps, until every pile was the test once. And the envelope stays closed.
- **Narrator** (l3b): Now the boss takes the exam. In the code, his name is Dummy Regressor. And he's wrong by one thousand, five hundred and fifty three rides.
- **Robot** (l3c): One dollar for every wrong ride. That's one thousand five hundred dollars! Every single day!
- **Teacher** (l4): And this is the Miss. She eats the boss's money. When we get better, she gets thinner.
- **Robot** (l5): She's huge! And she's looking at me!

### One Clue, One Line
- **Teacher** (m1): Let's start with one clue. The temperature. We want one straight line through this cloud.
- **Teacher** (m2): A line only needs two numbers. The start is your guess at zero degrees. The step is how many rides you add for every degree.
- **Teacher** (m4): Let's practise on three real days. I rounded them for you. At ten degrees, three thousand eight hundred rides. At twenty degrees, four thousand four hundred. At thirty degrees, five thousand nine hundred.
- **Teacher** (m5): First try. Start at one thousand, and add one hundred for every degree.
- **Robot** (m6): Ten degrees. I guess two thousand. I miss by one thousand eight hundred.
- **Robot** (m7): Twenty degrees. I guess three thousand. I miss by one thousand four hundred.
- **Robot** (m8): Thirty degrees. I guess four thousand. I miss by one thousand nine hundred. Ouch.
- **Teacher** (m9): That's five thousand one hundred in total. All your guesses were too low. So what would you change?
- **Robot** (m10): Bigger steps! Two hundred for every degree!
- **Teacher** (m11): Now your guesses are three thousand, five thousand, and seven thousand.
- **Robot** (m12): I miss by eight hundred, six hundred, and one thousand one hundred. That's two thousand five hundred. Less than half!
- **Narrator** (m13): That's all learning is. Guess. Measure the miss. Change the numbers. The machine does the same job with all the days, and finds the best two numbers.
- **Narrator** (m17): In the notebook, we make a model, and we call it line. Then we tell it to fit. Fit means, go and learn. And it prints the start, two thousand three hundred and ninety one, and the step, one hundred and forty.
- **Teacher** (m14): So start at about two thousand four hundred. And add one hundred and forty for every degree.
- **Robot** (m15): At twenty degrees... two thousand four hundred, plus twenty steps of one hundred and forty. That's two thousand eight hundred more. Five thousand two hundred rides!
- **Narrator** (m17b): Now the exam. With only the temperature, we miss by one thousand, two hundred and forty one.
- **Narrator** (n1): From one thousand five hundred and fifty three, down to one thousand two hundred and forty one. The boss saves three hundred dollars a day.
- **Robot** (n2): The Miss is shrinking!
- **Teacher** (n3): And you just learned simple linear regression. One clue, one line.

### The Case Of The Two Septembers
- **Boss** (o0): Robot! Two days in September. Both at twenty degrees. But on the second day, we had three thousand five hundred more rides! Why?
- **Robot** (o0b): I'm on the case, boss.
- **Robot** (o1): Both at twenty degrees. One had four thousand four hundred rides. The other had seven thousand nine hundred!
- **Teacher** (o2): Look at the years.
- **Robot** (o3): Twenty eleven. And twenty twelve. It's the second hill!
- **Teacher** (o4): So we give the machine a second clue, the year. We write zero for twenty eleven, and one for twenty twelve.
- **Teacher** (o5): And every clue gets its own price tag. The tag says how many rides that clue adds, or takes away.
- **Narrator** (o6): The machine found these tags. We rounded them. Every day starts at one thousand four hundred. Every degree adds one hundred and forty. And the second year adds two thousand.
- **Teacher** (o7): Now write the bill for the first day. Twenty degrees, and the year is zero.
- **Robot** (o8): One thousand four hundred to start. Twenty degrees make two thousand eight hundred. And two thousand times zero is nothing.
- **Robot** (o9): Together, four thousand two hundred. The real number was four thousand four hundred. So close!
- **Teacher** (o10): And the second day? Everything stays the same, but the year is one.
- **Robot** (o11): Now I add two thousand. Six thousand two hundred rides! With only the temperature, I said five thousand two hundred.
- **Teacher** (o12): The real number was seven thousand nine hundred. So we're still too low, but much closer.
- **Narrator** (o18): In the notebook, we only make the list of clues longer. The temperature and the year, eight hundred and sixty eight.
- **Narrator** (o18b): And if we add the humidity and the wind, eight hundred and twenty.
- **Robot** (o19): She's almost half her size!
- **Narrator** (o14): This is called multiple linear regression. Multiple only means more than one clue. And every clue has its own price tag, like a bill in a restaurant.

### Three Times Sunshine
- **Robot** (r0): Boss! Great news! It's raining!
- **Boss** (r0b): Why is that great?
- **Robot** (r0c): Sunshine is one. Rain is three. So rain is three times sunshine!
- **Boss** (r0d): You're fired.
- **Teacher** (r1): Here's what happened. In the file, the weather is a code. One means clear. Two means misty. And three means rain or snow.
- **Teacher** (r5): And a machine believes numbers. It thinks that rain is three times sunshine. And that mist is exactly in the middle.
- **Narrator** (r6): But look at the real days. From clear to mist, we lose about eight hundred rides. From mist to rain, we lose more than two thousand two hundred. That's not the same jump at all.
- **Teacher** (r7): So we use switches, like the light in your room. One switch for mist, and one switch for rain. On is one. Off is zero.
- **Robot** (r8): So a misty day is... mist on, rain off. One, zero.
- **Teacher** (r9): Good. And a rainy day?
- **Robot** (r10): Mist off, rain on. Zero, one. But where's the switch for a clear day?
- **Teacher** (r11): We don't need one. If both switches are off, it must be clear. So clear is our normal day.
- **Narrator** (r13): In the notebook, we ask a question, and multiply the answer by one. Is it misty? True becomes one, and false becomes zero. We do the same for the rain, and for the seasons. Then we cut the table again, with the same shuffle.
- **Narrator** (r14): Now we have eleven clues. And the miss falls to six hundred and nine.
- **Teacher** (r15): And here are the new price tags. Rain takes away about one thousand seven hundred rides.
- **Robot** (r16): And a holiday takes away about five hundred and fifty. People stay in bed!
- **Narrator** (r12): In books, these switches are called one hot encoding.
- **Robot** (r18): Six hundred and nine! Boss, am I still fired?

### Too Good To Be True
- **Robot** (t1): Boss! I found two more clues in the file. And now my miss is zero! I'm perfect!
- **Boss** (t1b): Zero?! You're a genius! I'll call the newspapers!
- **Teacher** (t1c): Put the phone down.
- **Narrator** (t2): Let's check. Two clues, casual and registered. And the exam really says zero.
- **Teacher** (t4): When a model is perfect, don't celebrate. Look at the clues. Which two did you use?
- **Robot** (t5): They're called casual, and registered.
- **Teacher** (t6): Casual is the number of rides by visitors. Registered is the number of rides by members.
- **Robot** (t7): On the first day, three hundred and thirty one by visitors, and six hundred and fifty four by members.
- **Teacher** (t8): Now add them up.
- **Robot** (t9): Nine hundred and eighty... five. Oh. That's the answer.
- **Teacher** (t10): It's the answer, cut into two pieces. Your model didn't learn anything about bikes. It learned to add.
- **Teacher** (t12): And it's six in the morning. The boss wants a number for today. So tell me. How many visitors came today?
- **Robot** (t13): I don't know. Today hasn't happened yet!
- **Narrator** (t14): This is called data leakage. The answer leaked into the clues.
- **Teacher** (t15): So for every clue, ask one question. Will I know this, at the moment when I have to guess?
- **Robot** (t16): The season, yes. The weather, yes, I have a forecast.
- **Robot** (t18): And the number of visitors, no. Goodbye, perfect model.

### Sixty Degrees
- **Robot** (u0): Boss! My line says, hotter is always better. At sixty degrees, we'll have ten thousand rides!
- **Boss** (u0b): At sixty degrees, the bikes melt! And so do I!
- **Teacher** (u1): Take something out of your pocket. Remember the cloud of dots? It climbed, and then it stopped.
- **Teacher** (u3): But a straight line can't know that. A line that climbs, climbs forever.
- **Teacher** (u5): So we need a bend. One force that lifts you up, and one force that pulls you down later.
- **Teacher** (u6): The lift is easy. Every degree adds rides. For the pull, we take the degrees, and multiply them by themselves. Ten times ten is one hundred. Twenty times twenty is four hundred. Thirty times thirty is nine hundred.
- **Robot** (u7): It starts small, and then it gets huge!
- **Teacher** (u8): Here are the machine's tags, rounded. The lift is two hundred and ninety for every degree. And the pull takes away six, times degrees times degrees.
- **Robot** (u9): Ten degrees. The lift is two thousand nine hundred. The pull is six hundred. That leaves two thousand three hundred.
- **Robot** (u10): Twenty degrees. The lift is five thousand eight hundred. The pull is two thousand four hundred. That leaves three thousand four hundred. Still climbing!
- **Robot** (u11): Thirty degrees. The lift is eight thousand seven hundred. The pull is five thousand four hundred. That leaves three thousand three hundred. It went down!
- **Narrator** (u12): So the hill has a top. The machine puts it between twenty three and twenty four degrees. That's T-shirt weather, but you don't melt. Nobody told the machine. It found that in the data.
- **Teacher** (u13): This is polynomial regression. It's a big name for a small trick. A clue times itself becomes an extra clue.
- **Narrator** (u14): In the notebook, it's one line. Temp times temp. And the exam says, five hundred and seventy one.
- **Robot** (u15): From one thousand five hundred and fifty three, to five hundred and seventy one!

### The Robot Gets Greedy
- **Robot** (v1): I've been thinking. More clues always made me better. So let's use all of them!
- **Teacher** (v2): All of what?
- **Robot** (v3): Everything! Every clue times itself! Every clue times every other clue! Temperature times summer! Humidity times wind times holiday!
- **Narrator** (v8): Okay, let's do what the robot wants. We take twelve clues, and we multiply them in every possible way, up to three at a time. That makes four hundred and fifty four clues.
- **Narrator** (v18): This cell is long, so pause if you need to. Mix puts all the clues on the same scale, and then multiplies them with each other. Every is our list of twelve clues. And at the end, we count the miss on the days that he studied.
- **Robot** (v9n): Three hundred and fifteen! That's my best score ever!
- **Teacher** (v10n): And on the practice exam?
- **Narrator** (v11n): Seven hundred and eighty.
- **Teacher** (v12): Three hundred and fifteen on the days you studied. Seven hundred and eighty on new days. What does that gap tell you?
- **Robot** (v13): I didn't learn. I memorised.
- **Narrator** (v14): This is called overfitting. With so many clues, the machine finds a private excuse for every day. It was windy, on a misty holiday, in spring, so add three hundred. That's not a pattern. That's gossip.
- **Teacher** (v15): Let's open the model, and look at the two biggest price tags.
- **Robot** (v16): Minus five hundred and seven thousand! And plus five hundred and one thousand! In a city with four thousand five hundred rides!
- **Teacher** (v17): One giant pulls down, and the other giant pulls up. They almost cancel each other. But push one a little, and the whole thing falls over.

### Pay For Your Luggage
- **Robot** (w1): I'm going on holiday! And I packed four hundred and fifty four things!
- **Boss** (w2): Read the sign, my friend. The fee is the weight, times itself.
- **Robot** (w3): So a bag of two kilos costs two times two. Four dollars. That's nothing!
- **Boss** (w4): And this one has one hundred kilos. One hundred times one hundred. Ten thousand dollars!
- **Robot** (w5): Ten thousand?! I don't need that many socks!
- **Teacher** (xx1): That's Ridge regression. Every price tag in the model is a bag. Before, the machine only wanted small misses. Now it wants small misses, and a small fee.
- **Teacher** (xx3): So the machine only keeps a big number if it's really worth it.
- **Narrator** (xx4): The giants shrink. The small tags stay almost free. And with Ridge, nobody gets thrown out. Everybody just gets lighter.
- **Teacher** (xx9): But how strong should the fee be? It's a knob. And we never guess a knob. We test it.
- **Narrator** (xx12): In the notebook, we try four fees in a loop. A fee of one, six hundred and eleven. Ten, five hundred and fifty three. One hundred, five hundred and fifteen. And one thousand? Six hundred and thirty four. That's too strong. Now even the good clues get squashed.
- **Robot** (xx13): Five hundred and fifteen! The same four hundred and fifty four clues, and now it's my best exam so far!

### Out With The Junk
- **Teacher** (y1): But do we really need four hundred and fifty four clues? Look at this one. The year, times the wind.
- **Robot** (y2): What does that even mean?
- **Robot** (z11): Yee ha! Come here, year times wind!
- **Narrator** (z12): This is the Lasso. It pulls the useless clues down to zero. Not small. Exactly zero. And a clue with a zero on its tag is out of the model.
- **Robot** (z13): Goodbye, wind times autumn!
- **Robot** (y4): But Ridge has a fee too. Why can't Ridge throw things out?
- **Teacher** (y5): Because of how it counts. Say that a junk clue gets a tiny tag. Zero point one. And by pure luck, it saves two cents.
- **Teacher** (y6): Ridge charges the number times itself.
- **Robot** (y7): Zero point one, times zero point one. That's only one cent. I save two, and I pay one. The junk stays!
- **Teacher** (y8): Lasso charges just the number. Zero point one costs ten cents.
- **Robot** (y9): Save two, and pay ten? Get out!
- **Narrator** (y11): In the notebook, we only change one word. Ridge becomes Lasso. And the miss is four hundred and ninety six.
- **Robot** (y12): And how many clues are left?
- **Narrator** (y13n): Eighty four.
- **Robot** (y14): Out of four hundred and fifty four? It threw out three hundred and seventy clues!
- **Narrator** (y15): And it's better than with all of them. So more clues are not always better. Useful clues are better.

### The Unlucky Twin
- **Teacher** (aa1): One thing you must know about Lasso. We have twins in this data. The temperature, and the feels like temperature. They say almost the same thing.
- **Teacher** (aa3): So let's try something. We train Lasso on one group of days. And then on another group.
- **Teacher** (aa8): In the first group, the temperature gets zero, and feels like gets everything.
- **Robot** (aa9): Poor temperature. Fired!
- **Teacher** (aa10): And in the second group, feels like gets zero, and the temperature gets everything.
- **Robot** (aa11): It fired the other one! That's not fair!
- **Narrator** (aa12): So be careful. A zero from Lasso doesn't mean that a clue is useless. Maybe it only had a twin.
- **Teacher** (bb1): If you want to keep both twins, you charge both fees at once. The Lasso fee throws out the junk. And the Ridge fee makes the twins share.
- **Teacher** (bb3): Because two small numbers are cheaper than a big one. Say the job is worth two. One twin takes it all. What does Ridge charge?
- **Robot** (bb4): Two times two. Four. And if they share, one times one, plus one times one. Only two! Sharing is cheaper!
- **Narrator** (bb7): This mix is called Elastic Net. And on our exam, it misses by five hundred and sixteen.
- **Robot** (bb8): So it isn't the winner?
- **Teacher** (bb9): Not this time. No model wins every game. That's why we test them all.

### Open The Envelope
- **Teacher** (cc1): So here's everybody on one board.
- **Narrator** (cc2): The lazy boss, one thousand five hundred and fifty three. One clue, one thousand two hundred and forty one. Four clues, eight hundred and twenty. Eleven clues, six hundred and nine. And the bend, five hundred and seventy one.
- **Narrator** (cc3): All the combinations without a fee, seven hundred and eighty. Elastic Net, five hundred and sixteen. Ridge, five hundred and fifteen. And Lasso, four hundred and ninety six.
- **Robot** (cc4): Lasso wins! Yee ha!
- **Robot** (dd1): Is it time? Can I open it? Please?
- **Teacher** (dd2): First tell me. Why did we keep it closed?
- **Robot** (dd3): Because I tried many models, and I picked the best one. So maybe I was a little lucky.
- **Teacher** (dd4): Perfect answer. In this envelope, there are one hundred and forty seven days that no model has ever seen. Open it.
- **Narrator** (dd5): We guess every hidden day, and we compare. And the average miss is... four hundred and fifty five.
- **Robot** (dd6): Four hundred and fifty five! It didn't memorise. It learned!
- **Teacher** (dd8): Here are all the hidden days. Further right means more real rides. Higher up means a bigger guess. And if a guess is perfect, the dot sits exactly on the line.
- **Robot** (dd9): Most of them are really close to the line!
- **Narrator** (dd10): On these days, the lazy boss loses one thousand seven hundred and twelve dollars a day. And our model, only four hundred and fifty five.
- **Teacher** (dd11): There's also a score called R squared. One is perfect. Zero means no better than the lazy boss. And we got zero point eight nine.
- **Robot** (dd12): Look at the Miss. She's so small. She's almost cute.

### Back To The Storm
- **Teacher** (ee1): Most people stop here. Don't. Look at your worst mistakes. That's where you learn the most.
- **Narrator** (ee2): Here are the three worst days from the envelope. And number one is the twenty ninth of October, twenty twelve. We guessed three thousand, seven hundred and sixty three. The truth was twenty two.
- **Robot** (ee3): The hurricane! That was me, at the start of the video!
- **Boss** (ee3b): I remember. I'm still wet.
- **Teacher** (ee4): And now you can explain it. What did the machine know about that day?
- **Robot** (ee5): Thirteen degrees. Windy. Raining. A normal work day.
- **Teacher** (ee6): Right. There's no clue called hurricane. And it had never seen a day like that. A model only knows the kind of days that it learned from.
- **Boss** (ee7): So if there's a storm warning, I don't ask the robot. I look out of the window!

### The Time Trap
- **Boss** (ff0): So we're finished! I can use it tomorrow!
- **Teacher** (ff0b): One more honest test, boss.
- **Teacher** (ff2): Luck picked our hidden days. So a hidden Tuesday often sat between a Monday and a Wednesday that the machine had already seen.
- **Robot** (ff3): That's easy. It's like guessing a missing word, when I can read the rest of the sentence.
- **Teacher** (ff4): Right. But tomorrow is different. Nobody has seen the day after tomorrow. So let's copy real life. Learn from the past, and guess the last three months.
- **Narrator** (ff5): In the notebook, we cut the table by date, and not by luck. The past is everything before October. And the future is the last ninety two days. Now it misses by seven hundred and sixty seven.
- **Robot** (ff6): Not four hundred and fifty five?
- **Teacher** (ff7): No. The future is harder than the middle. And this is the number that you should promise to your boss.
- **Narrator** (ff8): It's still much better than his own number. With four thousand six hundred every day, he loses more than sixteen hundred dollars a day, in those same three months.
- **Teacher** (ff9): So remember this. If your job is to guess the future, then test on the future.

### Put It To Work
- **Narrator** (gg1): The exams are over. So now the model learns from all seven hundred and thirty one days. Then we describe tomorrow. Twenty two degrees, dry, an autumn work day. And it says, expect seven thousand, five hundred and eighty one rides.
- **Narrator** (gg2): And we save the model in a file. Tomorrow, you open it, and it still knows everything.
- **Boss** (gg3): Call the whole team!
- **Teacher** (gg4): Now the same day, but with rain, and very wet air.
- **Robot** (gg5): Four thousand, three hundred and ninety three rides!
- **Boss** (gg6): Then half of the team can stay in bed. That saves me real money!
- **Robot** (gg7): Let me try something. Sixty degrees!
- **Teacher** (gg8): Robot, no.
- **Robot** (gg9): It says... minus fifteen thousand rides! People are bringing back bikes that they never took!
- **Teacher** (gg10): The hottest day in our data had about thirty two degrees. After that, the machine has no idea. So only ask about days like the ones it has seen.

### Your Turn
- **Teacher** (hh1): Let's see what you remember. Try to answer before the robot does. You find a temperature of eight hundred degrees in your file.
- **Robot** (hh2): A broken number! Repair it!
- **Teacher** (hh3): You find a day with almost no customers, and it was a big storm.
- **Robot** (hh4): Strange, but true. Keep it!
- **Teacher** (hh5): Your model misses by zero.
- **Robot** (hh6): Suspicious! The answer is hiding in the clues!
- **Teacher** (hh7): It's great on the learning days, and terrible on the exam.
- **Robot** (hh8): Overfitting! Charge a fee!
- **Teacher** (hh9): You have hundreds of clues, and most of them look like junk.
- **Robot** (hh10): Lasso. Yee ha!
- **Teacher** (hh11): Two clues say almost the same thing, and you want to keep both.
- **Robot** (hh12): Elastic Net! Nobody gets fired!
- **Teacher** (kk2): And it doesn't have to be bikes. These steps work for house prices, for electricity, for ice cream. For anything that you can count.
- **Narrator** (kk3): Now your homework. The file also knows the month, and the day of the week. Take the bend model, and turn the months and the weekdays into switches. Can you beat five hundred and seventy one? Write your number in the comments.
- **Boss** (mm1): Robot! How many bike rides today?
- **Robot** (mm2): One moment, boss. I'm looking out of the window.
- **Robot** (mm3): Sunny! Twenty two degrees! Seven thousand, five hundred and eighty one rides!
- **Boss** (mm4): And if you're wrong?
- **Robot** (mm5): Then it's because of the things I've never seen. But now I know how wrong I usually am.
- **Teacher** (mm6): That's a real data scientist.
- **Robot** (mm7): Teacher? Am I conscious yet?
- **Boss** (mm8): He's still not getting a raise.

## SHORT 1: 22 Rides Today Should We Delete This Day
- **Robot**: Yesterday, our bike shop had more than four thousand rides. Today... twenty two!
- **Boss**: That's a mistake in the file! Delete it!
- **Teacher**: Stop! Never delete a number, only because you don't like it. Let's play detective.
- **Teacher**: First, look at the date. Twenty ninth of October, twenty twelve. On that day, a hurricane hit the city.
- **Robot**: So twenty two is... true?
- **Narrator**: It's true. The file even says who rode. Twenty members, and two visitors.
- **Robot**: Two people visited the city, saw a hurricane, and said, let's rent a bike!
- **Teacher**: So that number is strange, but it's true. It stays. Now look at another day. The humidity is zero. That means, no water in the air. But on the same day, it was raining!
- **Robot**: Dry air, and rain? That's impossible!
- **Teacher**: So that one is a mistake. The sensor was broken. And we repair it. The day before was seventy eight. The day after was sixty five. So we go halfway. About seventy one.
- **Robot**: Impossible? Repair it. Strange, but true? Keep it!
- **Boss**: And tomorrow, I look out of the window.
- **Teacher**: A strange number like that is called an outlier. To build this machine with us, watch the full project on The Code Artist!

## SHORT 2: My Boss Says The Same Number Every Day
- **Boss**: How many bikes do we need today? Four thousand six hundred! Like every day!
- **Robot**: Boss, it's raining. I have an A I that can guess it.
- **Boss**: Four thousand six hundred! I don't need your A I!
- **Teacher**: Then let's have a contest. But first, how do we give marks? You guess five thousand rides, and the real number is four thousand. How far off are you?
- **Robot**: One thousand rides!
- **Teacher**: And if you guess three thousand?
- **Robot**: Also one thousand. Too high or too low, a miss is a miss!
- **Teacher**: Right. And then we take the average of all the misses. That's our score. Smaller is better.
- **Teacher**: Now the boss. On real days, he's wrong by one thousand five hundred and fifty three rides. And the robot's A I looks at the temperature. It's wrong by one thousand two hundred and forty one.
- **Robot**: I win! But... not by much.
- **Teacher**: And that's why we need the boss. Without him, you'd think that your A I is great.
- **Boss**: So I'm useful?
- **Robot**: You're the number to beat, boss.
- **Teacher**: The lazy guess always comes first. It's called a baseline. To build this machine with us, watch the full project on The Code Artist!

## SHORT 3: Two Days Same Temperature 3500 More Rides
- **Boss**: Two days in September. Both at twenty degrees. But on the second day, we had three thousand five hundred more bike rides! Why?
- **Robot**: I'm on the case, boss.
- **Teacher**: The robot's A I guesses the number of rides in a day. But it only looks at the temperature. So it can't see a difference. One clue is missing.
- **Teacher**: Detective, look at the years.
- **Robot**: Twenty eleven. And twenty twelve!
- **Teacher**: In the second year, many more people knew about the bikes. So we add a second clue, the year. We write zero for twenty eleven, and one for twenty twelve.
- **Teacher**: And every clue gets its own price tag. The tag says how many rides that clue adds, or takes away.
- **Narrator**: The machine found these tags. We rounded them. Every day starts at one thousand four hundred. Every degree adds one hundred and forty. And the second year adds two thousand.
- **Teacher**: Now write the bill for the first day. Twenty degrees, and the year is zero.
- **Robot**: One thousand four hundred to start. Twenty degrees make two thousand eight hundred. And two thousand times zero is nothing.
- **Robot**: Together, four thousand two hundred. The real number was four thousand four hundred. So close!
- **Teacher**: And the second day? Everything stays the same, but the year is one.
- **Robot**: Now I add two thousand. Six thousand two hundred rides! With only the temperature, I said five thousand two hundred.
- **Teacher**: The real number was seven thousand nine hundred. So we're still too low, but much closer.
- **Robot**: Case closed! A guess is just a bill. Every clue has a price tag, and you add them up.
- **Boss**: Do I have to pay that bill?
- **Teacher**: When a model uses more than one clue, it's called multiple regression. To build this machine with us, watch the full project on The Code Artist!

## SHORT 4: My AI Thinks Rain Is 3 Times Sunshine
- **Robot**: Boss! Great news! It's raining! My A I says that rain is three times sunshine!
- **Boss**: You're fired.
- **Teacher**: Wait, boss. It isn't his fault. Look at what we gave him.
- **Teacher**: His A I guesses how many people ride a bike. And in the file, the weather is a code. One means clear. Two means misty. And three means rain.
- **Teacher**: And a machine believes numbers. It thinks that rain is three times sunshine. And that mist is exactly in the middle.
- **Narrator**: But look at the real days. From clear to mist, we lose about eight hundred rides. From mist to rain, we lose more than two thousand two hundred. That's not the same jump at all.
- **Teacher**: So we use switches, like the light in your room. One switch for mist, and one switch for rain. On is one. Off is zero.
- **Robot**: So a misty day is... mist on, rain off. One, zero.
- **Teacher**: Good. And a rainy day?
- **Robot**: Mist off, rain on. Zero, one. But where's the switch for a clear day?
- **Teacher**: We don't need one. If both switches are off, it must be clear. So clear is our normal day.
- **Robot**: So words become switches. Click! Boss, am I still fired?
- **Boss**: Ask me when it stops raining.
- **Teacher**: In books, this trick is called one hot encoding. To build this machine with us, watch the full project on The Code Artist!

## SHORT 5: My AI Was Never Wrong And That Was The Problem
- **Robot**: Boss! My A I guesses how many bike rides we get. And it's never wrong! Not by a single ride!
- **Boss**: You're a genius! I'll call the newspapers!
- **Teacher**: Put the phone down. Nothing is perfect. Something is wrong here.
- **Teacher**: When an A I is perfect, don't celebrate. Robot, it learns from clues about every day. Which clues did you give it?
- **Robot**: They're called casual, and registered.
- **Teacher**: Casual is the number of rides by visitors. Registered is the number of rides by members.
- **Robot**: On the first day, three hundred and thirty one by visitors, and six hundred and fifty four by members.
- **Teacher**: Now add them up.
- **Robot**: Nine hundred and eighty... five. Oh. That's the answer.
- **Teacher**: It's the answer, cut into two pieces. Your model didn't learn anything about bikes. It learned to add.
- **Teacher**: And it's six in the morning. The boss wants a number for today. So tell me. How many visitors came today?
- **Robot**: I don't know. Today hasn't happened yet!
- **Boss**: Hello? Newspaper? Forget it.
- **Robot**: So before I use a clue, I ask. Will I know this, when I have to guess?
- **Teacher**: When the answer hides in the clues, it's called data leakage. To build this machine with us, watch the full project on The Code Artist!

## SHORT 6: At 60 Degrees My AI Expects 10000 Bikes
- **Robot**: Boss! At sixty degrees, we'll have more than ten thousand bike rides!
- **Boss**: At sixty degrees, the bikes melt! And so do I!
- **Teacher**: His A I only knows straight lines. Let me show you.
- **Teacher**: Every dot is one real day. Warmer days have more rides. But on the hottest days, it stops. And a straight line can't know that. A line that climbs, climbs forever.
- **Teacher**: So we need a bend. One force that lifts you up, and one force that pulls you down later.
- **Teacher**: The lift is easy. Every degree adds rides. For the pull, we take the degrees, and multiply them by themselves. Ten times ten is one hundred. Twenty times twenty is four hundred. Thirty times thirty is nine hundred.
- **Robot**: It starts small, and then it gets huge!
- **Teacher**: Here are the machine's tags, rounded. The lift is two hundred and ninety for every degree. And the pull takes away six, times degrees times degrees.
- **Robot**: Ten degrees. The lift is two thousand nine hundred. The pull is six hundred. That leaves two thousand three hundred.
- **Robot**: Twenty degrees. The lift is five thousand eight hundred. The pull is two thousand four hundred. That leaves three thousand four hundred. Still climbing!
- **Robot**: Thirty degrees. The lift is eight thousand seven hundred. The pull is five thousand four hundred. That leaves three thousand three hundred. It went down!
- **Boss**: So when do I sell the most?
- **Robot**: At about twenty three degrees. T-shirt weather, and nobody melts!
- **Teacher**: A clue, times itself, makes a line bend. That's polynomial regression. To build this machine with us, watch the full project on The Code Artist!

## SHORT 7: I Threw Out 370 Clues And My AI Got Better
- **Robot**: I'm going on holiday! I packed four hundred and fifty four things!
- **Boss**: Everything has to pay, my friend. Even the socks.
- **Teacher**: The robot's A I has the same problem. Four hundred and fifty four clues, to guess how many bikes people ride. And most of them are junk.
- **Teacher**: Look at this clue. The year, times the wind.
- **Robot**: What does that even mean?
- **Teacher**: Probably nothing. But by pure luck, it saves two cents. So let's say, every clue has to pay rent. And this one costs ten cents.
- **Robot**: Save two, and pay ten? Get out!
- **Teacher**: Do that with every clue. Three hundred and seventy are thrown out. Only eighty four stay.
- **Narrator**: And now the A I is better. On new days, it was wrong by seven hundred and eighty rides. Now it's wrong by only four hundred and ninety six.
- **Boss**: And what's in the suitcase now?
- **Robot**: A toothbrush. And one sock.
- **Teacher**: Throwing out useless clues like this is called Lasso. To build this machine with us, watch the full project on The Code Artist!

## SHORT 8: My AI Passed The Test Then It Met Tomorrow
- **Boss**: Robot! In the test, your A I was wrong by four hundred and fifty five rides. In real life, it's seven hundred and sixty seven! You lied to me!
- **Robot**: I didn't! I passed the test!
- **Teacher**: He did. But the test was too easy. Look at how we made it.
- **Teacher**: We hid some days, picked by luck, and the A I had to guess them. But then, a hidden Tuesday sits between a Monday and a Wednesday that it has already seen.
- **Robot**: That's easy. It's like guessing a missing word, when I can read the rest of the sentence.
- **Teacher**: Right. But nobody has seen the day after tomorrow. So a fair test looks like real life. Learn from the past, and guess the last three months.
- **Teacher**: And then we get seven hundred and sixty seven. That's worse. But it's honest.
- **Robot**: So my first test asked about yesterday. But my job is tomorrow.
- **Boss**: Next time, tell me the honest number first!
- **Teacher**: If your job is to guess the future, test on the future. To build this machine with us, watch the full project on The Code Artist!
