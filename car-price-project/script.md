# Full script

## LESSON: I Built An AI To Catch Overpriced Cars - Full Beginner Project
- **Robot** (a1): Today, I'm buying my first car! I saved for years!
- **Seller** (a2): My friend! Look at this beauty. A twenty eighteen Focus. Only sixteen thousand, nine hundred and ninety five pounds!
- **Robot** (a3): Wow! And the blue one? It's a Focus too. And it's from the same year.
- **Seller** (a4): Ah. That one is ten thousand, two hundred and ninety five.
- **Robot** (a5): Same car. Same year. And the red one costs almost seven thousand pounds more. Why?
- **Seller** (a6): It's a special price. For special people!
- **Robot** (a7): I'm special?!
- **Teacher** (a8): Robot. Put your wallet away.
- **Teacher** (a9): These two adverts are real. And in this video, you'll build a machine that looks at any car and tells you. Fair price, bargain, or rip off.
- **Narrator** (a10): It learns from almost eighteen thousand real adverts. You type the code with us, one small step at a time. And you don't need to know anything about machine learning.
- **Robot** (a11): And my money?
- **Teacher** (a12): Stays in your pocket, until the machine has seen both cars.

### What Is A Fair Price?
- **Teacher** (b1): So, how would your uncle check a price, without a computer?
- **Robot** (b2): He'd look at other cars. The same kind, the same age. And he'd see what people ask for them.
- **Teacher** (b3): That's the whole trick! Look at many cars, and learn what a car like this one usually costs.
- **Teacher** (b4): What we know about the car, those are the clues. How old is it? How far did it drive? How big is the engine?
- **Teacher** (b5): And what we want to guess is the price.
- **Robot** (b6): Clues go in. A price comes out!
- **Narrator** (b7): When a machine learns from examples to guess a number, we call it regression. That's all the word means.

### Open The Notebook
- **Narrator** (c1): Time to code. We use a notebook. You write a little code, you run it, and the answer appears right below. The easy way is Google Colab. It runs in your browser, and you install nothing. The link is in the description.
- **Narrator** (c2): The first step opens our file. Pandas is a tool for tables. And read csv reads the file. We call the table, cars.
- **Robot** (c3): Nothing happened!
- **Teacher** (c4): It did. The table is in the memory now. If you want to see it, you have to ask. Head shows you the first five rows.
- **Robot** (c5): Oh! One row is one car!
- **Teacher** (c6): And one column is one fact about it. The model. The year. The price that the seller wants, in pounds. And the mileage, that's how many miles it drove.
- **Narrator** (c7): How many cars do we have? Ask for the shape. Seventeen thousand, nine hundred and sixty five rows, and nine columns.
- **Robot** (c8): I visited eighteen thousand cars, and my feet don't hurt!

### The Car From The Future
- **Teacher** (d1): Never trust a file. Before you use it, look for things that can't be true. The easiest way is to ask for the smallest and the biggest number in every column.
- **Robot** (d2): The oldest car is from nineteen ninety six. And the newest is from... twenty sixty?!
- **Robot** (e1): A car from the year twenty sixty! Does it fly?
- **Seller** (e2): For you, my friend, of course it flies! Small extra fee.
- **Teacher** (e3): Somebody typed the wrong number. That's all.
- **Teacher** (f1): And there's more. The smallest engine is zero. A car with no engine!
- **Robot** (f2): That's not a car. That's a very heavy shopping trolley.
- **Narrator** (f3): Let's count them. Fifty one cars have an engine of zero.
- **Teacher** (f4): We can't know the real engine. But it's only fifty one cars, out of almost eighteen thousand. So we take them out.
- **Narrator** (f5): We keep the cars with a year up to twenty twenty. We keep the engines bigger than zero. And then we drop the duplicates. That means the same advert, twice.
- **Robot** (f6): Why is that bad? Two is better than one!
- **Teacher** (f7): Imagine that a question from your homework is also in your exam. You don't have to understand it. You just remember the answer.
- **Narrator** (f8): After cleaning, we have seventeen thousand, seven hundred and fifty nine cars.
- **Teacher** (g1): One more strange thing. The most expensive car in the file is a Focus. Almost fifty five thousand pounds!
- **Robot** (g2): Impossible! Throw it out!
- **Teacher** (g3): Careful. It has a much bigger engine than a normal Focus. Maybe it's a rare, special one. It's strange, but it isn't impossible.
- **Teacher** (g4): So here's the rule. Impossible goes out. Strange stays in.

### The Picture
- **Teacher** (h1): When you look at a used car, you don't think, this is from twenty seventeen. You think, this car is three years old. So we make a new column. The age.
- **Narrator** (h2): The newest cars in our file are from twenty twenty. So the age is twenty twenty, minus the year. And then we ask for a picture.
- **Narrator** (h3): Every dot is one car. Further right means older. Higher up means more expensive. What do you see?
- **Robot** (h4): It's a slide! Old cars are cheap!
- **Teacher** (h5): But look at the new cars, on the left. Some are cheap, and some cost a fortune. So the age isn't the whole story.

### The Envelope
- **Teacher** (i1): Before our machine learns anything, we prepare its final exam. We take one car out of five, and we hide it in an envelope.
- **Robot** (i2): Why?
- **Teacher** (i3): Because a good student can answer new questions. Not only the ones from the homework.
- **Robot** (i4): And where are my two cars?
- **Teacher** (i5): Both are in the envelope. So the machine will never see their prices. Until the end.
- **Narrator** (i6): In code, this is train test split. Test size says how many cars go into the envelope. And random state is the number of the shuffle. Use forty two, and you get the same cars as we do.
- **Narrator** (i7): Fourteen thousand, two hundred and seven cars to learn from. And three thousand, five hundred and fifty two in the envelope.

### The Lazy Dealer
- **Seller** (j1): You want to know the price of a car? Easy! Every car costs twelve thousand pounds!
- **Robot** (j2): This rusty one?
- **Seller** (j3): Twelve thousand!
- **Robot** (j4): And that fast one?
- **Seller** (j5): Twelve thousand! I'm a busy man.
- **Teacher** (k1): He's lazy. He says the average price, for every car. But he's useful. If our machine can't beat him, it has learned nothing.
- **Teacher** (k2): So let's measure how wrong he is. This car costs nine thousand. He says twelve.
- **Robot** (k3): He's wrong by three thousand pounds!
- **Teacher** (k4): And this one costs fourteen thousand.
- **Robot** (k5): Wrong by two thousand!
- **Teacher** (k6): Three thousand and two thousand is five thousand. Shared by two cars...
- **Robot** (k7): Two thousand five hundred pounds! On every car!
- **Narrator** (k8): That's our score for the whole video. On average, how many pounds are we wrong? Small is good.
- **Narrator** (l1): We write this exam only once. It cuts our learning cars into five piles. It learns from four piles, and tests itself on the last one. Then it swaps, until every pile was the test once. And the envelope stays closed.
- **Narrator** (l2): Now we send the lazy dealer into the exam. His name in the code is Dummy Regressor. And he's wrong by three thousand, seven hundred and thirteen pounds.
- **Robot** (l3): Three thousand seven hundred pounds! That's a whole holiday!
- **Teacher** (l4): This is the Miss. She eats the money that you lose. The better we get, the thinner she gets.
- **Robot** (l5): She's enormous!

### One Clue
- **Teacher** (m1): Let's start with one clue. The age. These are the average prices. One year old, about seventeen thousand. Two years, thirteen thousand. Three years, twelve.
- **Teacher** (m2): Now we want one simple rule. Start with the price of a new car. Then take away the same amount, for every year.
- **Narrator** (m3): The machine found the best rule. Start at seventeen thousand. And take away one thousand five hundred, for every year.
- **Robot** (m4): Let me try! Two years old. Seventeen thousand, minus three thousand. Fourteen thousand pounds!
- **Robot** (m5): Four years old. Minus six thousand. Eleven thousand pounds!
- **Teacher** (m6): Very good. And a car that's twelve years old?
- **Robot** (m7): Twelve times fifteen hundred is eighteen thousand. Seventeen, minus eighteen... Minus one thousand pounds?
- **Seller** (n1): Please. Take this car. I'll pay you a thousand pounds!
- **Robot** (n2): I love machine learning!
- **Teacher** (n3): That can't be right. We'll fix it soon. First, let's see how good the rule is.
- **Narrator** (o1): In the notebook, we make a model, and we call it line. Then we tell it to fit. Fit means, go and learn. And it prints the two numbers of our rule.
- **Narrator** (o2): Now the exam. With only the age, we're wrong by two thousand, seven hundred and six pounds.
- **Robot** (o3): I saved a thousand pounds! With one clue!
- **Teacher** (o4): And you just learned simple linear regression. One clue, one straight line.

### The Twins
- **Teacher** (p1): What else could tell us the price?
- **Robot** (p2): The mileage! A car that drove a lot is tired. So it must be cheaper!
- **Narrator** (p3): Two clues then. The age, and the mileage.
- **Robot** (p4): I'll type it! And run! Aaah! Red! Red everywhere! I broke the computer!
- **Teacher** (p5): You broke nothing. Everybody gets red errors, every day. Here's the secret. Don't read all of it. Read the last line.
- **Robot** (p6): Mileage, not in index.
- **Teacher** (p7): Look closely. You typed a big M. In the table, it's a small m. For Python, those are two different words.
- **Robot** (p8): One letter? Python is worse than my grandmother. Okay. Small m. Run!
- **Narrator** (p9): Two thousand, six hundred and ninety five.
- **Robot** (p10): That's only eleven pounds better! Why?
- **Teacher** (q1): Think about it. What happens to the miles, when a car gets older?
- **Robot** (q2): They go up. Every year, it drives more.
- **Teacher** (q3): So the old cars are also the cars with many miles. The two clues are like twins. They tell you almost the same story.
- **Narrator** (q4): When you've heard the story from one twin, the other twin can't surprise you. A good clue is a clue that tells you something new.

### Something New
- **Teacher** (r1): So, take two cars with the same age. What could still be different?
- **Robot** (r2): One is tiny. And the other one is a monster!
- **Teacher** (r3): So let's give the machine the size of the engine.
- **Narrator** (r4): We put three clues in a list. The age, the mileage, and the engine. The same model, and the same exam. One thousand, nine hundred and fourteen.
- **Robot** (r5): Almost eight hundred pounds better! The engine is a good clue!
- **Teacher** (r6): Now every clue has its own price tag, like a bill in a restaurant. One year takes away twelve hundred pounds. A thousand miles take away seventy. And one litre of engine adds six thousand two hundred.
- **Teacher** (r7): So write me a bill. The car is two years old. It drove twenty thousand miles. And it has a one litre engine.
- **Robot** (r8): The start is nine thousand three hundred. Two years, minus two thousand four hundred.
- **Robot** (r9): Twenty times seventy, minus one thousand four hundred. And one litre, plus six thousand two hundred.
- **Robot** (r10): Together, eleven thousand seven hundred pounds! I wrote a price tag!
- **Narrator** (r11): This is multiple linear regression. Multiple just means, more than one clue.

### What's In A Name?
- **Seller** (s1): This one is a small family car. And that one is a sports car. Same age, same miles!
- **Robot** (s2): So the same price?
- **Seller** (s3): Ha! Ha! Ha! No.
- **Teacher** (t1): The name of the car is a clue too. But a name is a word. And you can't multiply a word.
- **Robot** (t2): Then every name gets a number! Fiesta is one. Focus is two. Mustang is three!
- **Teacher** (t3): So a Mustang is three Fiestas? And if you add a Fiesta and a Focus, you get a Mustang?
- **Robot** (t4): Can I try that?
- **Teacher** (t5): No. We use switches. Every name gets its own switch. On is one, and off is zero.
- **Robot** (t6): My car is a Focus. So the Focus switch is one. And all the others are zero!
- **Narrator** (t7): Pandas does it for us. Get dummies turns every word into switches. The name, the fuel, and the gearbox. Then we join them to our table, and cut it again, with the same shuffle.
- **Robot** (t8): Zeros, zeros, and one single one. I can see the Focus!
- **Narrator** (t9): We add the switches to our clues, and we ask the exam. One thousand, three hundred and eighty three pounds.
- **Teacher** (t10): And these are the price tags of the names, compared with a Fiesta. A Focus adds two thousand two hundred pounds. A Mustang adds nine thousand.
- **Robot** (t11): And the Ka plus takes away three thousand eight hundred. Poor little car.
- **Narrator** (t12): In books, these switches are called one hot encoding. One is hot, and all the others are cold.

### The Tea Trick
- **Teacher** (u1): Do you remember the car that paid you a thousand pounds?
- **Robot** (u2): My favourite car!
- **Teacher** (u3): Our rule takes away the same money, every year. But real cars don't do that. In the first years, they lose a lot. Later, they lose only a little.
- **Robot** (u4): Like hot tea! First it cools down fast. And then slowly!
- **Teacher** (u5): Exactly! So our line has to bend. We take away money for every year. And then we give a little back. The age, times the age, times one hundred.
- **Teacher** (u6): Start at eighteen thousand eight hundred. Take away two thousand five hundred for every year. Try a car that's five years old.
- **Robot** (u7): Five years, minus twelve thousand five hundred. Five times five is twenty five, so I give back two thousand five hundred. That's eight thousand eight hundred!
- **Teacher** (u8): The real average is eight thousand, seven hundred and eighty six. You're wrong by fourteen pounds.
- **Robot** (u9): I'm a genius! And twelve years? Minus thirty thousand. Twelve times twelve is one hundred and forty four, so fourteen thousand four hundred back. Three thousand two hundred pounds!
- **Narrator** (u10): So nobody pays you to take an old car any more. This is polynomial regression. It sounds scary. But it's just a clue, times itself.
- **Narrator** (u11): In the notebook, that's one line. Age two is age times age. And the exam says, one thousand, two hundred and eighty one.
- **Robot** (u12): We lose only a third of what the lazy dealer loses!

### The Robot Gets Greedy
- **Robot** (v1): I don't need your eighteen thousand cars. I visited two hundred cars myself! And I wrote everything down!
- **Seller** (v2): He was here for nine days. He licked the windows.
- **Robot** (v3): It's called data collection.
- **Robot** (w1): And I had a brilliant idea. I mix all my clues. The age times the miles. The engine times the age times the age. So five clues became fifty five!
- **Narrator** (w2): Here's the robot's experiment. This cell is long, so pause if you need to. Mix multiplies the clues with each other, up to three at a time. Mine are his two hundred cars. And miss counts how many pounds he's wrong.
- **Robot** (w3): On my two hundred cars, I'm wrong by only one thousand, one hundred and sixty five! The best score ever!
- **Teacher** (w4): And on cars that you never saw?
- **Narrator** (w5): We have fourteen thousand of those. Let's ask him. Seven thousand, six hundred and nine!
- **Seller** (x1b): Ha! The robot is worse than me! Twelve thousand, my friend. Always twelve thousand!
- **Teacher** (y1): So, what happened?
- **Robot** (y2): I knew my two hundred cars by heart. Every scratch. But I didn't understand cars.
- **Teacher** (y3): Like a student who learns the old exam by heart. Perfect on the old questions, and lost on the new ones.
- **Narrator** (y4): This is called overfitting. The machine memorised, and it didn't learn.

### Make Memorising Expensive
- **Teacher** (aa1): How do you stop somebody from memorising?
- **Robot** (aa2): Take away his brain?
- **Teacher** (aa3): Nicer than that. We charge him a fee. Every big price tag in his model costs extra. So he only uses a big number when it really helps.
- **Teacher** (aa4): The first fee is called Ridge. It's the number, times itself. A tag of two costs four. A tag of one hundred costs ten thousand.
- **Robot** (aa5): So wild numbers are terribly expensive. And small numbers are almost free!
- **Teacher** (aa6): The second fee is called Lasso. It charges the number itself. So even a tiny useless clue has to pay rent. And if it can't pay, it's thrown out.
- **Robot** (aa7): Out! And don't come back!
- **Narrator** (aa8): And if you use both fees together, it's called Elastic Net.
- **Narrator** (bb1): Let's test all three. The same robot, the same two hundred cars. And again, cars that he never saw. Ridge, one thousand, seven hundred and thirteen. Lasso, one thousand, seven hundred and thirty four. And Elastic Net, one thousand, seven hundred and fourteen.
- **Robot** (bb2): From seven thousand six hundred, down to one thousand seven hundred! With the same cars!
- **Narrator** (cc1): And look at Lasso. The robot had fifty five clues. Lasso threw out thirty nine, and kept sixteen. And it's just as good.
- **Teacher** (cc2): One question is left. How big should the fee be? With a tiny fee, he memorises again. With a huge fee, he's too scared to learn anything.
- **Robot** (cc3): So somewhere in the middle!
- **Teacher** (cc4): Yes. And you never guess it. You try a few, and you keep the best.

### The Best Trick Of All
- **Teacher** (dd1): But there's something stronger than every clever trick. What would help the robot the most?
- **Robot** (dd2): More... cars?
- **Teacher** (dd3): More cars!
- **Narrator** (ee1): So we go back to all fourteen thousand cars. We use all our clues, with the switches. And we mix every clue with every other clue, two at a time, with a Ridge fee. One thousand and seventy eight pounds!
- **Robot** (ee2): Look at her! She's so thin!
- **Teacher** (ee3): Two hundred cars, you can learn by heart. Fourteen thousand cars, you can't. You have to understand them.
- **Narrator** (ee4): Remember that. A fee helps. But more good examples help even more.

### Open The Envelope
- **Robot** (ff1): It's time! Can I open it?
- **Teacher** (ff2): First, tell me why it was closed.
- **Robot** (ff3): Because we tried many models, and we picked the best one. So maybe we were a little lucky.
- **Teacher** (ff4): Perfect. In this envelope, there are three thousand, five hundred and fifty two cars that our machine has never seen. Open it.
- **Narrator** (gg1): The machine guesses every hidden car. And on average, it's wrong by one thousand and thirty two pounds.
- **Robot** (gg2): It works! It really works!
- **Teacher** (hh1): Here are all the hidden cars. Further right is the real price. Higher up is our guess. On the line, the guess is perfect.
- **Robot** (hh2): They're almost all on the line!
- **Narrator** (hh3): The lazy dealer loses three thousand, six hundred and sixty eight pounds on these cars. We lose one thousand and thirty two.
- **Teacher** (hh4): There's one more score, called R squared. Zero is as bad as the lazy dealer. One is perfect. We got zero point nine one.

### The Red Car And The Blue Car
- **Robot** (jj1): Mister seller! I'm back! And I brought a friend.
- **Seller** (jj2): A laptop?
- **Robot** (jj3): A judge.
- **Narrator** (kk1): We give the machine both cars. The age, the miles, the engine. But not the price. Then we put the fair price next to the real one.
- **Narrator** (kk2): The red car. The seller wants sixteen thousand, nine hundred and ninety five. The machine says, thirteen thousand, five hundred and nine.
- **Robot** (kk3): Three thousand five hundred pounds too much! Rip off!
- **Narrator** (kk4): And the blue car. The seller wants ten thousand, two hundred and ninety five. The machine says, twelve thousand, nine hundred and eighty eight.
- **Robot** (kk5): It's a bargain! I'll take it!
- **Teacher** (ll1): Wait. Why is it so cheap?
- **Robot** (ll2): Because he's a nice man?
- **Teacher** (ll3): Robot. What does our machine not know?
- **Robot** (ll4): It never saw the car. It doesn't know about scratches. Or an accident. Or... what's that smell?
- **Seller** (ll5): That's not a smell. That's history.
- **Teacher** (mm1): So the machine doesn't say, buy this car. It says, look closer. The red one may have expensive extras. And the blue one may have a secret.
- **Narrator** (mm2): That's what a good model does. It doesn't replace your brain. It shows your brain where to look.

### Be Honest
- **Narrator** (nn1): A good project also shows its worst mistake. Here it is. A small Focus, for twenty five thousand, nine hundred and ninety eight pounds. Our machine said thirteen thousand, seven hundred and eight.
- **Teacher** (nn2): Maybe it's a special car. Maybe somebody typed the wrong price. We don't know. And it's fine to say that.
- **Narrator** (nn3): Last step. We save the machine in a file. Tomorrow, you can open it, and it still knows everything.
- **Teacher** (oo1): And be careful. These adverts are from around twenty twenty. Since then, car prices have changed. So for a car today, you need adverts from today.
- **Robot** (oo2): A model gets old. Like milk.
- **Teacher** (oo3): Like milk.

### Your Turn
- **Teacher** (pp1): Quick test! Answer before the robot does. A car in your file was built in the year twenty sixty.
- **Robot** (pp2): Impossible! Out!
- **Teacher** (pp3): You add a new clue, and the score doesn't move.
- **Robot** (pp4): It's a twin! It told me nothing new!
- **Teacher** (pp5): Great on your own cars, and terrible on new ones.
- **Robot** (pp6): Memorised! Charge a fee! Or bring more cars!
- **Teacher** (pp7): A car is much cheaper than the machine says.
- **Robot** (pp8): Look closer. And smell it.
- **Narrator** (qq1): Now your homework. On the same page, you'll find files for other car makers. Change one word in the first step, and run the whole notebook again. How many pounds is your machine wrong? Write it in the comments.
- **Seller** (rr1): So, my friend. You take the blue one?
- **Robot** (rr2): First, three questions. Did it have an accident? Can my mechanic look at it? And can we open the windows?
- **Seller** (rr3): In twenty years, nobody ever asked me that.
- **Narrator** (rr4): Would you buy the blue car? Tell us why, or why not.
- **Teacher** (rr5): I'm proud of you, robot.
- **Robot** (rr6): Teacher? Am I conscious yet?
- **Teacher** (rr7): You didn't believe a price. That's a good start.

## SHORT 1: Same Car Same Year 6700 Pounds More
- **Robot**: Same car. Same year. But this one costs six thousand, seven hundred pounds more!
- **Seller**: It's a special price. For special people!
- **Teacher**: These are two real adverts. So how do you find out if somebody is cheating you?
- **Teacher**: Think of your uncle. How would he check a price, without a computer?
- **Robot**: He'd look at other cars. The same kind, the same age. And he'd see what people ask for them.
- **Teacher**: That's the whole trick! Look at many cars, and learn what a car like this one usually costs.
- **Teacher**: What we know about the car, those are the clues. How old is it? How far did it drive? How big is the engine?
- **Teacher**: And what we want to guess is the price.
- **Robot**: Clues go in. A price comes out!
- **Teacher**: So a machine looked at fourteen thousand other cars. And it learned what a car like this one usually costs.
- **Narrator**: For the red car, it says about thirteen thousand five hundred. The seller wants seventeen thousand.
- **Robot**: Three thousand five hundred pounds too much! I'm not that special.
- **Teacher**: Learning from old examples, to guess a number. That's called regression. We build the whole machine, with real data, in the full video on The Code Artist!

## SHORT 2: This Car Pays You To Take It
- **Seller**: Please, take this car. I'll pay you a thousand pounds!
- **Robot**: My A I says that's the right price!
- **Teacher**: Your A I only knows straight lines. Let's look at what it did.
- **Teacher**: Its rule is simple. A new car costs seventeen thousand. And every year takes away fifteen hundred. So, a car that's twelve years old?
- **Robot**: Twelve times fifteen hundred is eighteen thousand. Seventeen, minus eighteen. Minus one thousand pounds!
- **Teacher**: Our rule takes away the same money, every year. But real cars don't do that. In the first years, they lose a lot. Later, they lose only a little.
- **Robot**: Like hot tea! First it cools down fast. And then slowly!
- **Teacher**: Exactly! So our line has to bend. We take away money for every year. And then we give a little back. The age, times the age, times one hundred.
- **Teacher**: Here's the new rule. Start at eighteen thousand eight hundred. Take away two thousand five hundred a year. Try five years.
- **Robot**: Five years, minus twelve thousand five hundred. Five times five is twenty five, so I give back two thousand five hundred. That's eight thousand eight hundred!
- **Teacher**: The real average is eight thousand, seven hundred and eighty six. You're wrong by fourteen pounds.
- **Seller**: So... you don't want the car?
- **Robot**: Not for minus one thousand.
- **Teacher**: A clue, times itself, makes a line bend. That's polynomial regression. We build the whole machine, with real data, in the full video on The Code Artist!

## SHORT 3: Why My Best Clue Was Worth Only 11 Pounds
- **Robot**: I gave my A I a brilliant new clue. And it got better by... eleven pounds!
- **Seller**: Eleven pounds? That's a sandwich.
- **Teacher**: The A I guesses the price of a used car. It already knew the age. So the robot added the miles. How far did the car drive?
- **Teacher**: That sounds smart. But think. What happens to the miles, when a car gets older?
- **Robot**: They go up. Every year, it drives more.
- **Teacher**: So the old cars are also the cars with many miles. The two clues are like twins. They tell you almost the same story.
- **Narrator**: When you've heard the story from one twin, the other twin can't surprise you. A good clue is a clue that tells you something new.
- **Teacher**: So, take two cars with the same age. What could still be different?
- **Robot**: One is tiny. And the other one is a monster!
- **Teacher**: So give it a clue that isn't a twin. The size of the engine.
- **Narrator**: And now it's almost eight hundred pounds better. With one clue!
- **Robot**: So I don't need more clues. I need new ones!
- **Teacher**: Exactly. Don't ask, is this clue true? Ask, does it tell me something new? We build the whole machine, with real data, in the full video on The Code Artist!

## SHORT 4: My AI Was Perfect Until It Saw A New Car
- **Robot**: I'm the best car expert in the world! I visited two hundred cars, and I know every price!
- **Seller**: Okay, expert. How much is this one?
- **Robot**: Er... eight thousand? No. Fifty thousand? I never saw this one!
- **Teacher**: So, what went wrong, robot?
- **Robot**: I knew my two hundred cars by heart. On those, I was wrong by only eleven hundred pounds. On new cars, by more than seven thousand!
- **Teacher**: Like a student who learns the old exam by heart. Perfect on the old questions, and lost on the new ones.
- **Teacher**: And there are two ways to fix it. The first one. Make it expensive to memorise. Every wild number in his rule costs a fee. So he keeps his rule simple.
- **Narrator**: With the fee, he's wrong by only seventeen hundred pounds. On cars that he never saw.
- **Teacher**: And the second way is even better. Show him more cars. You can learn two hundred cars by heart. But not fourteen thousand.
- **Robot**: So I didn't need a better memory. I needed to understand!
- **Teacher**: When a machine memorises, and doesn't learn, it's called overfitting. We build the whole machine, with real data, in the full video on The Code Artist!

## SHORT 5: The Car From The Year 2060
- **Robot**: This car is from the year twenty sixty! Does it fly?
- **Seller**: For you, my friend? Of course it flies!
- **Teacher**: It's a real line, from a real file with eighteen thousand cars. If your A I learns from that, it learns nonsense.
- **Teacher**: So before you teach a machine, hunt for mistakes. And it's easy. Look at the smallest, and the biggest number in every column.
- **Robot**: The biggest year is twenty sixty. That can't be true.
- **Robot**: And the smallest engine is zero! A car with no engine!
- **Teacher**: Both are impossible. So they go out. Now this one. A Focus, for almost fifty five thousand pounds.
- **Robot**: Out!
- **Teacher**: Wait. It has a very big engine. Maybe it's a rare one. It's strange, but it's possible. So it stays.
- **Robot**: Impossible goes out. Strange stays in.
- **Seller**: And the flying one?
- **Teacher**: Out! That's called cleaning your data. We build the whole machine, with real data, in the full video on The Code Artist!

## SHORT 6: The Bargain My AI Was Suspicious About
- **Robot**: My A I says this car is worth thirteen thousand pounds. And he wants only ten thousand! I'll take it!
- **Teacher**: Stop! Why is it so cheap?
- **Seller**: Because I like him!
- **Teacher**: Let's look at what the A I knows. The age. The miles. The engine. And the name of the car.
- **Robot**: That's a lot!
- **Teacher**: And now, what doesn't it know?
- **Robot**: It never saw the car. It doesn't know about scratches. Or about an accident.
- **Teacher**: So there are two reasons for a low price. It's a real bargain. Or it has a problem that isn't in the data.
- **Robot**: Was it in an accident? Can my mechanic look at it? And what is that smell?
- **Seller**: That's not a smell. That's history.
- **Teacher**: An A I doesn't tell you what to buy. It tells you where to look. Would you buy it? We build the whole machine, with real data, in the full video on The Code Artist!
