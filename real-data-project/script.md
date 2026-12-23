# Full script

## LESSON: Build Your First Machine Learning Project With Real Data
- **Robot** (h1): Welcome to my bike shop! Today, I'm ready for three thousand, seven hundred and sixty three rides!
- **Narrator** (h2): Then the day happened.
- **Robot** (h3): Twenty two. Twenty two rides. In the whole city!
- **Teacher** (h4): Robot. Did you look out of the window?
- **Robot** (h5): There's a window?
- **Teacher** (i1): That was a real day, in a real city. And by the end of this video, you'll build the machine that made that guess. You'll also know why it was so wrong.
- **Narrator** (i2): This is one complete machine learning project, from a raw file to a finished model. You'll repair real data, train real models, and test them honestly.
- **Teacher** (i3): If you watched our regression for beginners video, you'll see all those ideas at work. If you didn't, don't worry. I explain every one of them again.
- **Robot** (i4): Can people code along?
- **Narrator** (i5): Yes. The data is free. The link is in the description, next to the full code. So press pause whenever you like.

### The Question
- **Teacher** (p1): Here's the job. A city has bikes on the street. You take one, you ride it, and you leave it somewhere else.
- **Robot** (p2): And I'm the manager!
- **Teacher** (p3): You are. And every morning, you decide how many people to call to work. They repair the bikes, and move them to the right places.
- **Robot** (p4): Easy. I'll call everybody. Every day!
- **Teacher** (p5): Then on a quiet day, you pay a lot of people to stand around.
- **Robot** (p6): Fine. Then I'll call nobody.
- **Teacher** (p7): Then on a busy day, the bikes are broken, or in the wrong place. And your customers walk home angry.
- **Narrator** (p8): So the manager needs one number, every morning. How many rides will there be today?
- **Teacher** (q1): When the answer is a number, we call it a regression problem. Regression only means this. Use examples you have, to guess a number you don't have.
- **Robot** (q2): And what are my examples?
- **Teacher** (q3): Old days. For every old day, we know two things. What the day was like, and how many rides there were.
- **Teacher** (q4): What the day was like, those are the clues. Was it warm? Was it raining? Was it a holiday?
- **Teacher** (q5): And the number of rides is the answer.
- **Robot** (q6): So the machine looks at the old days, and learns how the clues lead to the answer.
- **Teacher** (q7): Exactly. Then you give it the clues of a new day, and it gives you the answer.
- **Narrator** (q8): Clues in, number out. In books, the clues are called features, and the answer is called the target. Keep that picture in your head. The whole project is just this.

### Get Ready To Code
- **Teacher** (s1): If you only want to watch, sit back. If you want to code along, you need three things.
- **Narrator** (s2): One. Python, the language. Two. The data file, called day dot c s v. Download it from the link, unzip it, and put it in a new folder. Three. Two free tools, called pandas and scikit-learn.
- **Robot** (s3): Pandas? Like the bears?
- **Teacher** (s4): Pandas is for tables. Think of it as a spreadsheet without a mouse. And scikit-learn is a box full of models.
- **Narrator** (s5): You install both with one command. Then make a new Python file in the same folder as the data, and you're ready.

### Meet the Data
- **Narrator** (a1): The data comes from a bike system in Washington. It covers two full years, twenty eleven and twenty twelve. Two researchers prepared it, and shared it with everybody.
- **Narrator** (a2): We read the file, and we call the table days. Then we ask for its shape. Seven hundred and thirty one rows, and sixteen columns.
- **Robot** (a3): What's a row?
- **Teacher** (a4): One row is one day. And one column is one fact about that day.
- **Robot** (a5): But two years is seven hundred and thirty days. You have one too many!
- **Teacher** (a6): Good check! Twenty twelve was a leap year. It had one extra day. So the number is right.
- **Teacher** (a7): Now the columns. The date. The temperature. Hum is the humidity, which means how much water is in the air. And c n t is short for count. That's the number of rides.
- **Teacher** (a8): So the first row says, first of January, twenty eleven. Nine hundred and eighty five rides.
- **Robot** (a9): And the temperature is zero point three four. Zero point three four what?
- **Teacher** (a10): That's the most important question in this job. Before you use a number, ask what it means.
- **Narrator** (b1): The people who made this file squeezed the temperature. Minus eight degrees became zero. Thirty nine degrees became one. Everything else sits in between.
- **Teacher** (b2): So to get real degrees back, we stretch it again. From minus eight up to thirty nine is forty seven steps. So multiply by forty seven, and then take away eight.
- **Robot** (b3): Zero point three four, times forty seven. That's about sixteen. Take away eight. Eight degrees!
- **Teacher** (b4): Eight degrees Celsius, on the first of January. Does that sound possible?
- **Robot** (b5): Yes. Cold, but possible.
- **Teacher** (b6): Always ask that. If you get eighty degrees, you know that something went wrong.
- **Narrator** (b7): In Python, one line repairs the whole column. And we do the same for the other squeezed columns. The feels like temperature, the humidity, and the wind. Now the first three days say eight, nine, and one degree.
- **Robot** (b8): Numbers for humans. I like it.

### Two Broken Numbers
- **Teacher** (c1): Real data is never perfect. A sensor breaks, or somebody types the wrong number. So before we teach the machine, we play detective.
- **Robot** (c2): I was built for this!
- **Teacher** (c3): Here's the easiest trick. For every column, look at the smallest number, and the biggest number. The strange ones hide there.
- **Narrator** (c4): Let's do that. The smallest humidity is zero. And the smallest number of rides is twenty two.
- **Teacher** (c5): Start with the humidity. Zero percent. What would that mean?
- **Robot** (c6): No water in the air. None at all.
- **Robot** (d1): I'm in the middle of a desert. And even here, there's some water in the air!
- **Narrator** (d2): But our file says zero. And the same row also says that it was raining.
- **Robot** (d3): So the air was completely dry, while it rained on my head?
- **Teacher** (d4): That can't be true. The sensor was broken.
- **Teacher** (e1): The second broken number hides better. We have the temperature, and we have the feels like temperature. Those two should be close together. So look for the day with the biggest gap.
- **Narrator** (e1b): In Python, we take one column away from the other. That gives us the gap. Then we ask, on which day is the gap the biggest?
- **Narrator** (e2): Seventeenth of August, twenty twelve. The temperature is twenty six degrees. And it feels like zero.
- **Robot** (e3): In August? Did somebody leave a giant fridge open?
- **Teacher** (e4): It's another mistake. So, what do we do with these two days?
- **Robot** (e5): Delete them!
- **Teacher** (e6): We could. But only one number is broken. The rest of the day is fine. So let's repair it. Look at the neighbours. The day before, the humidity was seventy eight. The day after, it was sixty five.
- **Robot** (e7): So I go halfway between them. About seventy one!
- **Teacher** (e8): Perfect. And in August, the day before felt like twenty seven, and the day after felt like twenty five.
- **Robot** (e9): Halfway is twenty six. And the real temperature was twenty six too. It fits!
- **Narrator** (e10): In Python, we mark the broken numbers as missing. Then interpolate fills every hole, halfway between its neighbours.
- **Teacher** (f1): Now the last strange number. Twenty two rides. A normal day has about four thousand five hundred.
- **Robot** (f2): Broken! Delete it!
- **Teacher** (f3): Careful. First, look at the date. Twenty ninth of October, twenty twelve. On that day, a hurricane hit the city.
- **Robot** (f4): So twenty two is... true?
- **Narrator** (f5): It's true. The file even says who rode. Twenty members, and two visitors.
- **Robot** (f6): Two people visited the city, saw a hurricane, and said, let's rent a bike!
- **Teacher** (f7): That's the difference. A broken number is a mistake, so you repair it. A strange number can be the truth, so you keep it. Never delete a number only because you don't like it.

### Look Before You Leap
- **Teacher** (g1): Before any machine learning, we look at the data with our own eyes. Here's every day, from left to right. Higher up means more rides.
- **Robot** (g2): It looks like two hills!
- **Teacher** (g3): Why do you think it goes up and down?
- **Robot** (g4): Summer and winter! Nobody wants to ride with a frozen nose.
- **Teacher** (g5): Right. Now compare the two hills.
- **Robot** (g6): The second one is higher.
- **Narrator** (g7): In the second year, more people knew about the bikes. So the same kind of day brought many more rides. Remember that. It becomes a very strong clue.
- **Teacher** (g8): Next picture. Every dot is one day. Further right means warmer. Higher up means more rides. What do you see?
- **Robot** (g9): It's a cloud. But the cloud climbs. Warmer days, more rides!
- **Teacher** (g10): So temperature is a useful clue. Now look at the hottest days, on the far right.
- **Robot** (g11): It stops climbing. It even comes down a little.
- **Teacher** (g12): Put that in your pocket. We'll need it later.
- **Narrator** (g13): And here's the weather. A clear day brings about four thousand nine hundred rides. A misty day, four thousand. And a rainy day, only one thousand eight hundred.
- **Robot** (g14): Nobody likes a wet seat.
- **Teacher** (g15): So we already have ideas, before we train any model. The temperature matters. The year matters. The rain matters. If the machine tells us something different later, we ask why.

### The Sealed Envelope
- **Teacher** (j1): Now the most important rule of the whole project. Imagine that you have an exam tomorrow. And tonight, I give you all the answers.
- **Robot** (j2): I'd get one hundred percent!
- **Teacher** (j3): And would I know if you understood anything?
- **Robot** (j4): No. And please don't ask.
- **Teacher** (j5): So we hide some days from the machine. We take one hundred and forty seven days, put them in an envelope, and close it.
- **Teacher** (j6): The machine learns from the other five hundred and eighty four days. And we open the envelope only once, at the very end.
- **Robot** (j7): Can I look just a little?
- **Teacher** (j8): No. If you look, you start to choose the model that fits exactly those days. And then the exam tells you nothing.
- **Narrator** (j9): Luck picks the days, like cards from a shuffled pack. In Python, it's called train test split. Test size, zero point two, means that twenty percent goes into the envelope. And random state is the number of the shuffle. Use forty two like us, and you get the same cards.
- **Robot** (k1): But I need to know if I'm getting better before the end!
- **Teacher** (k2): Of course. So you need practice exams. Take your five hundred and eighty four days, and cut them into five piles.
- **Teacher** (k3): Learn from four piles, and test yourself on the fifth. Then swap, until every pile was the test once. Then take the average.
- **Narrator** (k4): This is called cross validation. Every day gets a turn as an exam question. And the envelope stays closed.
- **Teacher** (k5): And how do we give marks? We count the miss. You guess five thousand rides, and the real number is four thousand. How far off are you?
- **Robot** (k6): One thousand rides!
- **Teacher** (k7): And if you guess three thousand?
- **Robot** (k8): Also one thousand. Too high or too low, a miss is a miss.
- **Teacher** (k9): Right. Then we take the average of all the misses. That's the score. And like in golf, smaller is better.
- **Narrator** (k10): In books, this is the mean absolute error. But it's just the average miss.
- **Teacher** (l1): Now we need somebody to beat. Meet the lazy guesser. He never looks at the day. He always says the average, about four thousand six hundred.
- **Robot** (l2): Sunshine? Four thousand six hundred. Hurricane? Four thousand six hundred. Relax!
- **Narrator** (l3): Here's our practice exam in Python. We write it once, and we use it for every model. K fold makes the five piles. Cross val score runs the five tests. And the lazy guesser misses by one thousand, five hundred and fifty three rides.
- **Teacher** (l4): So that's the number to beat. And this is the Miss. She's as big as our mistake. When the model gets better, she shrinks.
- **Robot** (l5): She's huge! And she's looking at me!
- **Teacher** (l6): Then let's make her small.

### One Clue, One Line
- **Teacher** (m1): We start simple. One clue, the temperature. And we want one straight line through this cloud.
- **Teacher** (m2): A line only needs two numbers. The start is your guess at zero degrees. The step is how many rides you add for every degree.
- **Robot** (m3): So my guess is the start, plus one step for every degree.
- **Teacher** (m4): Let's practise on three real days. I rounded them for you. At ten degrees, three thousand eight hundred rides. At twenty degrees, four thousand four hundred. At thirty degrees, five thousand nine hundred.
- **Teacher** (m5): First try. Start at one thousand, and add one hundred for every degree.
- **Robot** (m6): Ten degrees. One thousand, plus ten times one hundred. I guess two thousand. I miss by one thousand eight hundred.
- **Robot** (m7): Twenty degrees. I guess three thousand. I miss by one thousand four hundred.
- **Robot** (m8): Thirty degrees. I guess four thousand. I miss by one thousand nine hundred. Ouch.
- **Teacher** (m9): That's five thousand one hundred in total. All your guesses were too low. So what would you change?
- **Robot** (m10): Bigger steps! Two hundred for every degree!
- **Teacher** (m11): Good idea. Now your guesses are three thousand, five thousand, and seven thousand.
- **Robot** (m12): I miss by eight hundred, six hundred, and one thousand one hundred. That's two thousand five hundred in total. Less than half!
- **Narrator** (m13): That's all learning is. Guess. Measure the miss. Change the numbers. The machine does the same job with all five hundred and eighty four days, and finds the best two numbers.
- **Teacher** (m14): Here's what it found. Start at about two thousand four hundred. And add one hundred and forty for every degree.
- **Robot** (m15): So at twenty degrees... two thousand four hundred, plus twenty steps of one hundred and forty. That's two thousand eight hundred more. Five thousand two hundred rides!
- **Teacher** (m16): And that's how you read a model. One degree warmer, about one hundred and forty more rides.
- **Narrator** (m17): In Python, we make a model. Then we tell it to fit. Fit means, go and learn. And it prints the step, one hundred and forty, and the start, two thousand three hundred and ninety one. Then we run the practice exam. We miss by one thousand, two hundred and forty one.
- **Teacher** (m18): Look inside that exam. The five piles gave five different marks. The best was about one thousand one hundred and fifty. The worst was about one thousand three hundred.
- **Robot** (m19): So if I only tested one pile, I could be lucky. Or unlucky!
- **Teacher** (m20): That's why we take the average of all five.
- **Narrator** (n1): From one thousand five hundred and fifty three, down to one thousand two hundred and forty one.
- **Robot** (n2): She's smaller! The Miss is shrinking!
- **Teacher** (n3): One clue, one line. That's simple linear regression. It's a good start. But many dots are still far from the line.

### Same Temperature, More Rides
- **Robot** (o1): I found a mystery! Two September days, both at twenty degrees. One had four thousand four hundred rides. The other had seven thousand nine hundred!
- **Teacher** (o2): Look at the years.
- **Robot** (o3): Twenty eleven. And twenty twelve. It's the second hill!
- **Teacher** (o4): So we give the machine a second clue, the year. We write zero for twenty eleven, and one for twenty twelve.
- **Teacher** (o5): And every clue gets its own price tag. The tag says how many rides that clue adds, or takes away.
- **Narrator** (o6): The machine found these tags. We rounded them. Every day starts at one thousand four hundred. Every degree adds one hundred and forty. And the second year adds two thousand.
- **Teacher** (o7): Now write the bill for the first day. Twenty degrees, and the year is zero.
- **Robot** (o8): One thousand four hundred to start. Twenty degrees make two thousand eight hundred. And two thousand times zero is nothing.
- **Robot** (o9): Together, four thousand two hundred. The real number was four thousand four hundred. So close!
- **Teacher** (o10): And the second day? Everything stays the same, but the year is one.
- **Robot** (o11): Now I add two thousand. Six thousand two hundred rides!
- **Teacher** (o12): The real number was seven thousand nine hundred. So we're still too low.
- **Robot** (o13): But with only the temperature, I said five thousand two hundred. So this is much closer!
- **Narrator** (o14): This is multiple linear regression. Multiple only means more than one clue. And every clue has its own price tag, like a bill in a restaurant.
- **Teacher** (o15): Let's add two more clues. The humidity, and the wind. What do you expect from the wind?
- **Robot** (o16): More wind, fewer rides. Nobody likes to cycle into a wall of air.
- **Teacher** (o17): And the machine agrees. Every extra kilometre per hour of wind takes away about sixty rides. A minus on a tag only means, more of this, fewer rides.
- **Narrator** (o18): In Python, we only make the list of clues longer. With two clues, we miss by eight hundred and sixty eight. With four clues, eight hundred and twenty.
- **Robot** (o19): Four clues, and she's almost half her size!
- **Teacher** (o20): One warning. A price tag is not a proof. It only says that two things move together in our data, when the other clues stay the same. The year never rented a bike. People did.

### Words Become Switches
- **Teacher** (r1): Next clue, the weather. In the file, it's a code. One means clear. Two means misty. And three means rain or snow.
- **Robot** (r2): Great, it's already a number! Just put it in!
- **Teacher** (r3): Careful. What's three, compared with one?
- **Robot** (r4): Three times as much. So rain is... three times sunshine?
- **Teacher** (r5): That's what the machine would believe! It would also believe that the jump from clear to mist is exactly as big as the jump from mist to rain.
- **Narrator** (r6): But look at the real days. From clear to mist, we lose about eight hundred rides. From mist to rain, we lose more than two thousand two hundred. Those jumps aren't the same at all.
- **Teacher** (r7): So we use switches, like the light in your room. One switch for mist, and one switch for rain. On is one. Off is zero.
- **Robot** (r8): So a misty day is... mist on, rain off. One, zero.
- **Teacher** (r9): Good. And a rainy day?
- **Robot** (r10): Mist off, rain on. Zero, one. But where's the switch for a clear day?
- **Teacher** (r11): We don't need one. If both switches are off, it must be clear. So clear is our normal day. And each switch tells you how different it is from normal.
- **Narrator** (r12): The same trick works for the seasons. Winter is the normal one. Spring, summer and autumn each get a switch. In books, this is called one hot encoding.
- **Narrator** (r13): In Python, we ask a question, and multiply the answer by one. True becomes one, and false becomes zero. Then we cut the data again. Same shuffle number, so the same days stay in the envelope.
- **Narrator** (r14): Now we have eleven clues. And the miss falls from eight hundred and twenty, to six hundred and nine.
- **Teacher** (r15): And here are the price tags of the switches. Rain takes away about one thousand seven hundred rides.
- **Robot** (r16): And a holiday takes away about five hundred and fifty. People stay in bed!
- **Teacher** (r17): Maybe. The tag tells you how much. It doesn't tell you why.
- **Robot** (r18): Six hundred and nine! I can't be stopped!

### Too Good To Be True
- **Robot** (t1): Teacher! I found two more clues in the file, and now my model is perfect! It misses by zero!
- **Teacher** (t2): Zero?
- **Robot** (t3): Zero! I'm a genius. Call the newspapers.
- **Teacher** (t4): When a model is perfect, don't celebrate. Get suspicious. Which two clues?
- **Robot** (t5): They're called casual, and registered.
- **Teacher** (t6): Let's see what they mean. Casual is the number of rides by visitors. Registered is the number of rides by members.
- **Robot** (t7): Yes! On the first day, three hundred and thirty one by visitors, and six hundred and fifty four by members.
- **Teacher** (t8): Now add them up.
- **Robot** (t9): Nine hundred and eighty... five. Oh. That's the answer.
- **Teacher** (t10): It's the answer, cut into two pieces. Your model didn't learn anything about bikes. It learned to add.
- **Robot** (t11): But it works!
- **Teacher** (t12): Does it? It's six in the morning. You want to know how many rides there will be today. So tell me. How many visitors came today?
- **Robot** (t13): I don't know. Today hasn't happened yet!
- **Narrator** (t14): This is called data leakage. The answer leaked into the clues. It happens in real companies too. And it's dangerous, because it looks like success.
- **Teacher** (t15): So for every clue, ask one question. Will I know this, at the moment when I have to guess?
- **Robot** (t16): The season, yes. A holiday, yes. The weather?
- **Teacher** (t17): You have a forecast. It can be a little wrong, and then your guess gets a little worse. But you have it.
- **Robot** (t18): And the number of visitors, no. Goodbye, perfect model.
- **Narrator** (t19): In Python, you can check it yourself. The exam says zero. And casual plus registered is the count, on every single day. So we leave both of them out.

### When Hotter Is Not Better
- **Teacher** (u1): Take something out of your pocket. Remember the cloud of dots? It climbed, and then it stopped.
- **Robot** (u2): On the hottest days, people rode a little less.
- **Teacher** (u3): But a straight line can't know that. A line that climbs, climbs forever. Thirty five degrees, more rides. Forty five degrees, even more.
- **Robot** (u4): And at sixty degrees, the whole city is cycling, while the tyres melt!
- **Teacher** (u5): So we need a bend. One force that lifts you up, and one force that pulls you down later.
- **Teacher** (u6): The lift is easy. Every degree adds rides. For the pull, we take the degrees, and multiply them by themselves. Ten times ten is one hundred. Twenty times twenty is four hundred. Thirty times thirty is nine hundred.
- **Robot** (u7): It starts small, and then it gets huge!
- **Teacher** (u8): And that's what we want from a pull. Here are the machine's tags, rounded. The lift is two hundred and ninety for every degree. And the pull takes away six, times degrees times degrees.
- **Robot** (u9): Ten degrees. The lift is two thousand nine hundred. The pull is six hundred. That leaves two thousand three hundred.
- **Robot** (u10): Twenty degrees. The lift is five thousand eight hundred. The pull is two thousand four hundred. That leaves three thousand four hundred. Still climbing!
- **Robot** (u11): Thirty degrees. The lift is eight thousand seven hundred. The pull is five thousand four hundred. That leaves three thousand three hundred. It went down!
- **Narrator** (u12): So the hill has a top. The machine puts it between twenty three and twenty four degrees. That's T-shirt weather, but you don't melt. Nobody told the machine. It found that in the data.
- **Teacher** (u13): This is polynomial regression. It's a big name for a small trick. A clue times itself becomes an extra clue.
- **Narrator** (u14): In Python, it's one line. Temp times temp. And now, with twelve clues, we miss by five hundred and seventy one.
- **Robot** (u15): From one thousand five hundred and fifty three, to five hundred and seventy one!

### The Robot Gets Greedy
- **Robot** (v1): I've been thinking. More clues always made me better. So let's use all of them!
- **Teacher** (v2): All of what?
- **Robot** (v3): Everything! Every clue times itself! Every clue times every other clue! Temperature times summer! Humidity times wind times holiday!
- **Teacher** (v4): You know, that's not a silly idea. Look at this. In winter, one extra degree brings about two hundred and sixteen more rides. In summer, one extra degree brings about two.
- **Robot** (v5): Two hundred?
- **Teacher** (v6): No. Two. In winter, everybody waits for one warm day. In summer, every day is warm. So the temperature and the season work together.
- **Narrator** (v7): When one clue changes what another clue means, we call it an interaction. And to show it to the machine, we multiply the two clues.
- **Narrator** (v8): So let's do what the robot wants. We take twelve clues, and we multiply them in every possible way, up to three at a time. That makes four hundred and fifty four clues.
- **Robot** (v9): Look! On my learning days, I only miss by three hundred and fifteen! That's my best score ever!
- **Teacher** (v10): And on the practice exam?
- **Robot** (v11): Seven hundred and eighty. Wait. That's worse than before!
- **Teacher** (v12): Three hundred and fifteen on the days you studied. Seven hundred and eighty on new days. What does that gap tell you?
- **Robot** (v13): I didn't learn. I memorised.
- **Narrator** (v14): This is called overfitting. Four hundred and fifty four clues, and fewer than five hundred days to learn from. So the machine finds a private excuse for almost every day. It was windy, on a misty holiday, in spring, so add three hundred. That's not a pattern. That's gossip.
- **Teacher** (v15): Let's open the model, and look at the two biggest price tags.
- **Robot** (v16): Minus five hundred and seven thousand! And plus five hundred and one thousand! In a city with four thousand five hundred rides!
- **Teacher** (v17): One giant pulls down, and the other giant pulls up. They almost cancel each other. But if you push one of them a little, the whole thing falls over.
- **Narrator** (v18): In Python, polynomial features makes all the combinations. The three means, up to three clues at a time. And here's our problem in two numbers. Practice, three hundred and fifteen. Exam, seven hundred and eighty.
- **Robot** (v19): The Miss is growing again!
- **Teacher** (v20): Don't panic. We don't have to throw the idea away. We have to control it.

### Ridge: Pay For Your Luggage
- **Robot** (w1): I'm going on holiday! And I packed four hundred and fifty four things!
- **Teacher** (w2): You can bring them all. But read the sign. The fee is the weight, times itself.
- **Robot** (w3): So a bag of two kilos costs two times two. Four dollars. That's nothing! And my big bag has one hundred kilos.
- **Teacher** (w4): One hundred times one hundred. Ten thousand dollars.
- **Robot** (w5): Ten thousand?! I don't need that many socks!
- **Teacher** (xx1): That's Ridge regression. Every price tag in the model is a bag, and the size of the number is its weight. Before, the machine only wanted small misses. Now it wants small misses, and a small fee.
- **Robot** (xx2): So a giant tag of five hundred thousand...
- **Teacher** (xx3): Is suddenly terribly expensive. The machine only keeps a big number if it's really worth it.
- **Narrator** (xx4): So the giants shrink. The small tags stay almost free. And the model stops memorising. With Ridge, nobody gets thrown out. Everybody just gets lighter.
- **Teacher** (xx5): But the fee must be fair. It only looks at the size of a number. And a tag gets bigger or smaller when you change the unit. So first, we put all the clues on the same scale.
- **Teacher** (xx6): Take the temperature. A normal day has fifteen and a half degrees. And a typical day is about eight and a half away from that. So we call eight and a half, one step.
- **Robot** (xx7): Twenty four degrees is one step above normal. So I write plus one! And seven degrees is one step below. Minus one!
- **Narrator** (xx8): Do that for every clue, and they all speak the same language. That's the job of the standard scaler.
- **Teacher** (xx9): Now, how strong should the fee be? It's a knob. And we never guess a knob. We test it.
- **Narrator** (xx10): No fee at all, seven hundred and eighty. A tiny fee of one, six hundred and eleven. A fee of ten, five hundred and fifty three. One hundred, five hundred and fifteen. And one thousand? Six hundred and thirty four. Now the fee is too strong, and even the good clues get squashed.
- **Robot** (xx11): Not too loose, and not too tight. One hundred!
- **Narrator** (xx12): In Python, the fee is called alpha. We try five fees in a loop, and every one takes the same practice exam.
- **Robot** (xx13): Five hundred and fifteen! The same four hundred and fifty four clues, and now it's my best exam so far!

### Lasso: Out With The Junk
- **Teacher** (y1): But do we really need four hundred and fifty four clues? Look at this one. The year, times the wind.
- **Robot** (y2): What does that even mean?
- **Teacher** (y3): Probably nothing. So we want a model that's brave enough to say, this clue doesn't help. Throw it out.
- **Robot** (z11): Yee ha! Come here, year times wind!
- **Narrator** (z12): This is the Lasso. It pulls the useless clues down to zero. Not small. Exactly zero. And a clue with a zero on its tag is out of the model.
- **Robot** (z13): Goodbye, wind times autumn!
- **Robot** (y4): But Ridge has a fee too. Why can't Ridge throw things out?
- **Teacher** (y5): Because of how it counts. Say that a junk clue gets a tiny tag. Zero point one. And by pure luck, it saves two cents of misses.
- **Teacher** (y6): Ridge charges the number times itself.
- **Robot** (y7): Zero point one, times zero point one. That's only one cent. I save two, and I pay one. The junk stays!
- **Teacher** (y8): Lasso charges just the number. Zero point one costs ten cents.
- **Robot** (y9): Save two, and pay ten? Get out!
- **Narrator** (y10): That's the whole difference. For Ridge, a tiny number is almost free. For Lasso, even a tiny number has to earn its place.
- **Narrator** (y11): In Python, we change one word, and we test the knob again. The best fee here is twenty. And the miss is four hundred and ninety six.
- **Robot** (y12): And how many clues are left?
- **Teacher** (y13): Eighty four.
- **Robot** (y14): Out of four hundred and fifty four? It threw out three hundred and seventy clues!
- **Narrator** (y15): And it's better than with all of them. So more clues are not always better. Useful clues are better.
- **Robot** (y16): Four hundred and ninety six! We're under five hundred!

### The Unlucky Twin
- **Teacher** (aa1): There's one thing you must know about Lasso. We have twins in this data. The temperature, and the feels like temperature.
- **Robot** (aa2): They say almost the same thing.
- **Teacher** (aa3): So let's try an experiment. We pick one hundred and twenty days by luck, train a model, and look at the twins' price tags. Then we pick another one hundred and twenty days, and do it again.
- **Narrator** (aa4): First, plain regression. In the first group, the temperature gets minus two thousand. And feels like gets plus two thousand eight hundred.
- **Robot** (aa5): Warm days are bad for bikes?!
- **Narrator** (aa6): Now the second group. The temperature gets plus one thousand eight hundred. And feels like gets minus one thousand one hundred.
- **Teacher** (aa7): Same city, same weather, and the opposite story. The machine can't tell the twins apart. So it plays one against the other.
- **Teacher** (aa8): Now Lasso. In the first group, the temperature gets zero, and feels like gets everything.
- **Robot** (aa9): Poor temperature. Fired!
- **Teacher** (aa10): And in the second group, feels like gets zero, and the temperature gets everything.
- **Robot** (aa11): It fired the other one! That's not fair!
- **Narrator** (aa12): And that's the danger. Read only the first model, and you'd say, temperature doesn't matter. But it does. It was only unlucky.
- **Teacher** (bb1): So we charge both fees at once. The Lasso fee throws out the junk. And the Ridge fee makes twins share.
- **Robot** (bb2): Why do they share?
- **Teacher** (bb3): Because two small numbers are cheaper than a big one. Say the job is worth two. One twin takes it all. What does Ridge charge?
- **Robot** (bb4): Two times two. Four. And if they share, one times one, plus one times one. Only two! Sharing is cheaper!
- **Narrator** (bb5): This mix is called Elastic Net. In the first group, the twins get four hundred, and five hundred and seventy five. In the second group, four hundred and eighty six, and three hundred and fifty seven. Both twins keep their job, both times.
- **Narrator** (bb6): Here's that experiment in Python. Three models, two groups of days, and always the tags of the same two clues.
- **Narrator** (bb7): And with all four hundred and fifty four clues, Elastic Net misses by five hundred and sixteen on our practice exam. The mix is called l one ratio. Zero point nine means, a lot of Lasso, and a little Ridge.
- **Robot** (bb8): So it isn't the winner?
- **Teacher** (bb9): Not this time. No model wins every game. That's why we test them all.

### Pick the Winner
- **Teacher** (cc1): Here's everybody on one board. The same five piles, and the same exam.
- **Narrator** (cc2): The lazy guesser, one thousand five hundred and fifty three. One clue, one thousand two hundred and forty one. Four clues, eight hundred and twenty. Eleven clues, six hundred and nine. And the bend, five hundred and seventy one.
- **Narrator** (cc3): All the combinations without a fee, seven hundred and eighty. Elastic Net, five hundred and sixteen. Ridge, five hundred and fifteen. And Lasso, four hundred and ninety six.
- **Robot** (cc4): Lasso wins! Yee ha!
- **Teacher** (cc5): Now a question that people really argue about. The bend model has twelve clues. You can explain it to your boss in one minute. But it misses by seventy five rides more.
- **Teacher** (cc6): Lasso is better. But it has eighty four strange clues, and nobody can explain them in one minute. So which one do you choose?
- **Robot** (cc7): The best one! Or... the one that I understand?
- **Narrator** (cc8): There's no wrong answer. It depends on what a mistake costs, and who has to trust the model. Tell us in the comments which one you'd use.
- **Teacher** (cc9): Today, we send Lasso to the final.

### Open the Envelope
- **Robot** (dd1): Is it time? Can I open it? Please?
- **Teacher** (dd2): First tell me. Why did we keep it closed?
- **Robot** (dd3): Because I used the practice exam to pick my model, and to turn my knobs. So that score might be a little lucky.
- **Teacher** (dd4): Perfect answer. In this envelope, there are one hundred and forty seven days that no model has ever seen. Open it.
- **Narrator** (dd5): We guess every hidden day, and we compare. And the average miss is... four hundred and fifty five.
- **Robot** (dd6): Four hundred and fifty five! That's even better than in practice!
- **Teacher** (dd7): A little better, yes. That part is luck. The important thing is that the two scores are close. So our model didn't memorise. It learned.
- **Teacher** (dd8): Here are all the hidden days. Further right means more real rides. Higher up means a bigger guess. And if a guess is perfect, the dot sits exactly on the line.
- **Robot** (dd9): Most of them are really close to the line!
- **Narrator** (dd10): The lazy guesser misses these same days by one thousand seven hundred and twelve. So our model removed almost three quarters of the mistake.
- **Teacher** (dd11): There's also a score called R squared. One is perfect. Zero means no better than the lazy guesser. And we got zero point eight nine.
- **Robot** (dd12): Look at the Miss. She's so small. She's almost cute.
- **Teacher** (dd13): Now say it in normal words, for the manager. A normal day has about four thousand five hundred rides. And on average, we're wrong by about one ride in ten.

### Where Does It Fail?
- **Teacher** (ee1): Most people stop here. Don't. Look at your worst mistakes. That's where you learn the most.
- **Narrator** (ee2): Here are the three worst days from the envelope. And number one is the twenty ninth of October, twenty twelve. We guessed three thousand, seven hundred and sixty three. The truth was twenty two.
- **Robot** (ee3): The hurricane! That was me, at the start of the video!
- **Teacher** (ee4): That was you. And now you can explain it. What did the machine know about that day?
- **Robot** (ee5): Thirteen degrees. Windy. Raining. A normal work day. So it said, not a great day. But it didn't say, stay at home!
- **Teacher** (ee6): Because there's no clue called hurricane. And it had never seen a day like that. A model only knows the kind of days that it learned from.
- **Narrator** (ee7): So don't bend the whole model to please one strange day. Make a rule for people. If there's a storm warning, don't ask the machine.
- **Teacher** (ee8): Now the third one. That was a public holiday. And there are only twenty one holidays in the whole file. So the machine had very few examples.
- **Robot** (ee9): Few examples, weak guesses.
- **Teacher** (ee10): Exactly. A good project doesn't hide that. It says, here you can trust me, and here you can't.

### The Time Trap
- **Robot** (ff1): So we're finished! We can use it tomorrow!
- **Teacher** (ff2): One more honest test. Luck picked our hidden days. So a hidden Tuesday often sat between a Monday and a Wednesday that the machine had already seen.
- **Robot** (ff3): That's easy. It's like guessing a missing word, when I can read the rest of the sentence.
- **Teacher** (ff4): Right. But tomorrow is different. Nobody has seen the day after tomorrow. So let's copy real life. Learn from the past, and guess the last three months.
- **Narrator** (ff5): In Python, we cut the table by date, and not by luck. The model learns from everything before October, twenty twelve. Then it guesses October, November and December. And now it misses by seven hundred and sixty seven.
- **Robot** (ff6): Not four hundred and fifty five?
- **Teacher** (ff7): No. The future is harder than the middle. And this is the number that you should promise to your boss.
- **Narrator** (ff8): It's still much better than the lazy guesser. He misses those same three months by one thousand seven hundred and fifty five. But now we know the honest number, before our customers find out.
- **Teacher** (ff9): So remember this. If your job is to guess the future, then test on the future.

### Put It to Work
- **Teacher** (gg1): Now we can use it. The exams are over, so no day has to hide any more. For the final model, we let it learn from all seven hundred and thirty one days.
- **Narrator** (gg2): Then we save it to a file. Tomorrow, you load that file, and you don't have to train again. And now we describe a day. Twenty two degrees, an autumn work day, dry, with a little wind. And the machine says, expect seven thousand, five hundred and eighty one rides.
- **Robot** (gg3): Call the whole team!
- **Teacher** (gg4): Now change the forecast. The same day, but with rain, and very wet air.
- **Robot** (gg5): Four thousand, three hundred and ninety three. Half of the team can stay in bed!
- **Narrator** (gg6): And that's the real product. Not a score. A better decision, every morning.
- **Robot** (gg7): Let me try something. Sixty degrees!
- **Teacher** (gg8): Robot, no.
- **Robot** (gg9): It says... minus fifteen thousand rides! People are bringing back bikes that they never took!
- **Teacher** (gg10): The hottest day in our data had about thirty two degrees. After that, the machine has no idea. It just follows its curve off a cliff. So only ask about days like the ones it has seen.
- **Narrator** (gg11): The same is true for time. This data ends in twenty twelve. And a model gets old, like milk. So a real team keeps giving it new days, and trains it again.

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
- **Narrator** (kk1): Here's the whole project on one board. Ask a question that has a number as the answer. Repair what's broken. Hide an envelope. Beat the lazy guesser. Add clues, one idea at a time. Control them with a fee. Open the envelope once. And study your worst mistakes.
- **Teacher** (kk2): And it doesn't have to be bikes. These steps work for house prices, for electricity, for ice cream. For anything that you can count.
- **Narrator** (kk3): Now your homework. The file also knows the month, and the day of the week. Take the bend model with its twelve clues, and turn the months and the weekdays into switches. Can you beat five hundred and seventy one?
- **Robot** (kk4): I tried it. You can!
- **Narrator** (kk5): Write your best number in the comments. But only the practice exam. No looking in the envelope!
- **Robot** (mm1): My bike shop is open again! And today, I looked out of the window.
- **Teacher** (mm2): And?
- **Robot** (mm3): Sunny! Twenty two degrees! I'm ready for seven thousand, five hundred and eighty one rides!
- **Teacher** (mm4): I'm proud of you.
- **Robot** (mm5): Teacher? Am I conscious yet?
- **Teacher** (mm6): Today, you checked your own mistakes. That's closer than most people get.

## SHORT 1: Never Delete A Number Just Because It Looks Wrong

- **Robot** (x1): Twenty two bike rides! In a city that makes four thousand five hundred a day!
- **Teacher** (x2): Is that number broken, or is it true? Choose wrong, and your A I learns a lie.
- **Teacher** (x3): These are real days of a city bike system. For every day, we know the weather, and the number of rides. And two numbers look very strange.
- **Teacher** (c5): First, the humidity. That's how much water is in the air. One day says zero percent. What would that mean?
- **Robot** (c6): No water in the air. None at all.
- **Narrator** (d2): But the same row in the file also says that it was raining.
- **Robot** (d3): So the air was completely dry, while it rained on my head?
- **Teacher** (d4): That can't be true. The sensor was broken.
- **Teacher** (e6): So let's repair it. Look at the neighbours. The day before, the humidity was seventy eight. The day after, it was sixty five.
- **Robot** (e7): So I go halfway between them. About seventy one!
- **Teacher** (f1): Now the other one. Twenty two rides. A normal day has about four thousand five hundred.
- **Robot** (f2): Broken! Delete it!
- **Teacher** (f3): Careful. First, look at the date. Twenty ninth of October, twenty twelve. On that day, a hurricane hit the city.
- **Robot** (f4): So twenty two is... true?
- **Narrator** (f5): It's true. The file even says who rode. Twenty members, and two visitors.
- **Robot** (f6): Two people visited the city, saw a hurricane, and said, let's rent a bike!
- **Teacher** (f7): That's the difference. A broken number is a mistake, so you repair it. A strange number can be the truth, so you keep it. Never delete a number only because you don't like it.
- **Robot** (z1): Broken? Repair it. Strange but true? Keep it!
- **Teacher** (z2): Exactly. To build the whole project with us, watch the full video on The Code Artist!

## SHORT 2: The Lazy AI That Might Beat Yours

- **Robot** (x1): This A I never looks at anything. And it might still beat yours!
- **Teacher** (x2): Meet the lazy guesser. Every real project needs him.
- **Teacher** (x3): We want to guess how many bike rides a city makes in one day. But first, how do we give marks to a guess?
- **Teacher** (k5): And how do we give marks? We count the miss. You guess five thousand rides, and the real number is four thousand. How far off are you?
- **Robot** (k6): One thousand rides!
- **Teacher** (k7): And if you guess three thousand?
- **Robot** (k8): Also one thousand. Too high or too low, a miss is a miss.
- **Teacher** (k9): Right. Then we take the average of all the misses. That's the score. And like in golf, smaller is better.
- **Teacher** (l1): Now the lazy guesser. He never looks at the day. He always says the average, about four thousand six hundred.
- **Robot** (l2): Sunshine? Four thousand six hundred. Hurricane? Four thousand six hundred. Relax!
- **Narrator** (l3): We tested him on real days. And he misses by one thousand, five hundred and fifty three rides.
- **Teacher** (l4): So that's the number to beat. And this is the Miss. She's as big as our mistake. When the model gets better, she shrinks.
- **Robot** (l5): She's huge! And she's looking at me!
- **Teacher** (l6): Then let's make her small.
- **Teacher** (m14): So we train a real model. It only looks at the temperature. Start at two thousand four hundred rides, and add one hundred and forty for every degree.
- **Narrator** (n1): From one thousand five hundred and fifty three, down to one thousand two hundred and forty one.
- **Robot** (n2): She's smaller! The Miss is shrinking!
- **Robot** (z1): And what if my model misses by one thousand six hundred?
- **Teacher** (z2): Then it learned nothing. The lazy guesser is better, and he's free.
- **Teacher** (z3): So always build the lazy one first. To build the whole project with us, watch the full video on The Code Artist!

## SHORT 3: Two Days Same Temperature 3500 More Rides

- **Robot** (x1): Two days. Both at twenty degrees. But one had three thousand five hundred more bike rides!
- **Teacher** (x2): One clue is missing. Let's find it.
- **Teacher** (x3): These are two real September days, in the same city. One had four thousand four hundred rides. The other had seven thousand nine hundred.
- **Teacher** (o2): The temperature is the same. But look at the years.
- **Robot** (o3): Twenty eleven. And twenty twelve!
- **Teacher** (o4): In the second year, many more people knew about the bikes. So we give the machine two clues. The temperature, and the year. Zero for twenty eleven, and one for twenty twelve.
- **Teacher** (o5): And every clue gets its own price tag. The tag says how many rides that clue adds, or takes away.
- **Narrator** (o6): The machine found these tags. We rounded them. Every day starts at one thousand four hundred. Every degree adds one hundred and forty. And the second year adds two thousand.
- **Teacher** (o7): Now write the bill for the first day. Twenty degrees, and the year is zero.
- **Robot** (o8): One thousand four hundred to start. Twenty degrees make two thousand eight hundred. And two thousand times zero is nothing.
- **Robot** (o9): Together, four thousand two hundred. The real number was four thousand four hundred. So close!
- **Teacher** (o10): And the second day? Everything stays the same, but the year is one.
- **Robot** (o11): Now I add two thousand. Six thousand two hundred rides!
- **Teacher** (o12): The real number was seven thousand nine hundred. So we're still too low.
- **Robot** (o13): But with only the temperature, I said five thousand two hundred. So this is much closer!
- **Narrator** (o14): This is multiple linear regression. Multiple only means more than one clue. And every clue has its own price tag, like a bill in a restaurant.
- **Robot** (z1): So a guess is just a bill. I can read a bill!
- **Teacher** (z2): To build the whole project with us, watch the full video on The Code Artist!

## SHORT 4: Why AI Thinks Rain Is Three Times Sunshine

- **Robot** (x1): My A I thinks that rain is three times sunshine!
- **Teacher** (x2): It isn't stupid. We told it so. Let me show you.
- **Teacher** (x3): We want to guess how many bike rides a city makes in one day. And the weather is a very good clue.
- **Teacher** (r1): In our file, the weather is a code. One means clear. Two means misty. And three means rain or snow.
- **Robot** (r2): Great, it's already a number! Just put it in!
- **Teacher** (r3): Careful. What's three, compared with one?
- **Robot** (r4): Three times as much. So rain is... three times sunshine?
- **Teacher** (r5): That's what the machine would believe! It would also believe that the jump from clear to mist is exactly as big as the jump from mist to rain.
- **Narrator** (r6): But look at the real days. From clear to mist, we lose about eight hundred rides. From mist to rain, we lose more than two thousand two hundred. Those jumps aren't the same at all.
- **Teacher** (r7): So we use switches, like the light in your room. One switch for mist, and one switch for rain. On is one. Off is zero.
- **Robot** (r8): So a misty day is... mist on, rain off. One, zero.
- **Teacher** (r9): Good. And a rainy day?
- **Robot** (r10): Mist off, rain on. Zero, one. But where's the switch for a clear day?
- **Teacher** (r11): We don't need one. If both switches are off, it must be clear. So clear is our normal day. And each switch tells you how different it is from normal.
- **Narrator** (r12): The same trick works for the seasons. Winter is the normal one. Spring, summer and autumn each get a switch. In books, this is called one hot encoding.
- **Robot** (z1): So words become switches. Click!
- **Teacher** (z2): To build the whole project with us, watch the full video on The Code Artist!

## SHORT 5: My AI Was Perfect And That Was The Problem

- **Robot** (x1): My A I is perfect! It misses by zero!
- **Teacher** (x2): Then something is very wrong.
- **Teacher** (x3): We want to guess how many bike rides a city makes in one day. The machine learns from old days, and from clues about those days.
- **Teacher** (t4): When a model is perfect, don't celebrate. Get suspicious. Which two clues?
- **Robot** (t5): They're called casual, and registered.
- **Teacher** (t6): Let's see what they mean. Casual is the number of rides by visitors. Registered is the number of rides by members.
- **Robot** (t7): Yes! On the first day, three hundred and thirty one by visitors, and six hundred and fifty four by members.
- **Teacher** (t8): Now add them up.
- **Robot** (t9): Nine hundred and eighty... five. Oh. That's the answer.
- **Teacher** (t10): It's the answer, cut into two pieces. Your model didn't learn anything about bikes. It learned to add.
- **Robot** (t11): But it works!
- **Teacher** (t12): Does it? It's six in the morning. You want to know how many rides there will be today. So tell me. How many visitors came today?
- **Robot** (t13): I don't know. Today hasn't happened yet!
- **Narrator** (t14): This is called data leakage. The answer leaked into the clues. It happens in real companies too. And it's dangerous, because it looks like success.
- **Teacher** (t15): So for every clue, ask one question. Will I know this, at the moment when I have to guess?
- **Robot** (t16): The season, yes. A holiday, yes. The weather?
- **Teacher** (t17): You have a forecast. It can be a little wrong, and then your guess gets a little worse. But you have it.
- **Robot** (t18): And the number of visitors, no. Goodbye, perfect model.
- **Robot** (z1): If it looks too good to be true, look for the leak.
- **Teacher** (z2): To build the whole project with us, watch the full video on The Code Artist!

## SHORT 6: Why Hotter Is Not Always Better For AI

- **Robot** (x1): My A I says that at sixty degrees, the whole city goes cycling!
- **Teacher** (x2): Because it only thinks in straight lines. One small trick fixes that.
- **Teacher** (x3): Every dot here is one real day. Further right is warmer. Higher up means more bike rides. The dots climb, and then they stop.
- **Teacher** (u3): But a straight line can't know that. A line that climbs, climbs forever. Thirty five degrees, more rides. Forty five degrees, even more.
- **Teacher** (u5): So we need a bend. One force that lifts you up, and one force that pulls you down later.
- **Teacher** (u6): The lift is easy. Every degree adds rides. For the pull, we take the degrees, and multiply them by themselves. Ten times ten is one hundred. Twenty times twenty is four hundred. Thirty times thirty is nine hundred.
- **Robot** (u7): It starts small, and then it gets huge!
- **Teacher** (u8): And that's what we want from a pull. Here are the machine's tags, rounded. The lift is two hundred and ninety for every degree. And the pull takes away six, times degrees times degrees.
- **Robot** (u9): Ten degrees. The lift is two thousand nine hundred. The pull is six hundred. That leaves two thousand three hundred.
- **Robot** (u10): Twenty degrees. The lift is five thousand eight hundred. The pull is two thousand four hundred. That leaves three thousand four hundred. Still climbing!
- **Robot** (u11): Thirty degrees. The lift is eight thousand seven hundred. The pull is five thousand four hundred. That leaves three thousand three hundred. It went down!
- **Narrator** (u12): So the hill has a top. The machine puts it between twenty three and twenty four degrees. That's T-shirt weather, but you don't melt. Nobody told the machine. It found that in the data.
- **Teacher** (u13): This is polynomial regression. It's a big name for a small trick. A clue times itself becomes an extra clue.
- **Robot** (z1): A big scary name, and it's just degrees times degrees.
- **Teacher** (z2): To build the whole project with us, watch the full video on The Code Artist!

## SHORT 7: I Gave My AI 454 Clues And It Got Worse

- **Robot** (x1): I gave my A I four hundred and fifty four clues. And it got worse!
- **Teacher** (x2): Because most of them are junk. Let's throw it out.
- **Teacher** (x3): We want to guess how many bike rides a city makes in one day. We had twelve clues, like the temperature and the rain. And the robot multiplied them in every possible way.
- **Robot** (v9): Look! On my learning days, I only miss by three hundred and fifteen! That's my best score ever!
- **Teacher** (v10): And on the practice exam?
- **Robot** (v11): Seven hundred and eighty. Wait. That's worse than with the twelve clues alone!
- **Teacher** (v12): Three hundred and fifteen on the days you studied. Seven hundred and eighty on new days. What does that gap tell you?
- **Robot** (v13): I didn't learn. I memorised.
- **Teacher** (y5): So we charge a fee for every clue. Say that a junk clue gets a tiny price tag. Zero point one. And by pure luck, it saves two cents of misses.
- **Teacher** (y6): One kind of fee is called Ridge. It charges the number times itself.
- **Robot** (y7): Zero point one, times zero point one. That's only one cent. I save two, and I pay one. The junk stays!
- **Teacher** (y8): The other kind is called Lasso. It charges just the number. Zero point one costs ten cents.
- **Robot** (y9): Save two, and pay ten? Get out!
- **Narrator** (y11): So we use Lasso. And now the miss on the exam is only four hundred and ninety six.
- **Robot** (y12): And how many clues are left?
- **Teacher** (y13): Eighty four.
- **Robot** (y14): Out of four hundred and fifty four? It threw out three hundred and seventy clues!
- **Narrator** (y15): And it's better than with all of them. So more clues are not always better. Useful clues are better.
- **Robot** (z1): More clues aren't better. Useful clues are better.
- **Teacher** (z2): To build the whole project with us, watch the full video on The Code Artist!

## SHORT 8: The Test That Makes Your AI Look Too Good

- **Robot** (x1): My A I passed the test! Then it met the future, and it got much worse!
- **Teacher** (x2): The test was too easy. And many people never notice.
- **Teacher** (x3): We want to guess how many bike rides a city makes in one day. The machine learned from old days. To test it, we hid some days, picked by luck. And it missed by only four hundred and fifty five rides.
- **Teacher** (ff2): One more honest test. Luck picked our hidden days. So a hidden Tuesday often sat between a Monday and a Wednesday that the machine had already seen.
- **Robot** (ff3): That's easy. It's like guessing a missing word, when I can read the rest of the sentence.
- **Teacher** (ff4): Right. But tomorrow is different. Nobody has seen the day after tomorrow. So let's copy real life. Learn from the past, and guess the last three months.
- **Narrator** (ff5): So the machine learns from everything before October. Then it guesses October, November and December. And now it misses by seven hundred and sixty seven.
- **Robot** (ff6): Not four hundred and fifty five?
- **Teacher** (ff7): No. The future is harder than the middle. And this is the number that you should promise to your boss.
- **Narrator** (ff8): It's still much better than the lazy guesser. He misses those same three months by one thousand seven hundred and fifty five. But now we know the honest number, before our customers find out.
- **Teacher** (ff9): So remember this. If your job is to guess the future, then test on the future.
- **Robot** (z1): So my first test asked about yesterday. And my job is tomorrow.
- **Teacher** (z2): Exactly. To build the whole project with us, watch the full video on The Code Artist!
