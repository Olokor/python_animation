"""
script.py - every word of the lesson.  One row per line:  id SPEAKER text     N = narrator, T = teacher, R = robot.  "= title" starts a chapter.
~ at the end = a longer pause. Words used as cues live in pages.py and sets.py.  Every number in here is checked by data.py.
"""
SAY = {'Scikit-learn': 'Sigh kit learn', 'A I': 'A.I.', 'ReLU': 'ray loo', 'Keras': 'Kerras', 'Colab': 'Co-lab', 'C N N': 'C.N.N.', 'softmax': 'soft max', 'MobileNet': 'Mobile Net', 'ImageNet': 'Image Net', 'TensorFlow': 'Tensor Flow'}
TEXT = """
h1 R I am seventy four percent sure that this is a Chihuahua.
h2 T That's a flower.
h3 R A very calm Chihuahua.~
h4 N This robot has just learned to recognise dog breeds from photos. On its exam, it got ninety three percent right. And it still called a flower a Chihuahua. By the end of this video, you'll know how to build it. And you'll know exactly why it did that.
h5 T We start from zero. First, what deep learning is. Then we build the whole project, step by step, with real photos, real code and real results. Including the bad ones.
h6 R Especially the bad ones.
h7 N Every chapter is in the timeline under this video, so you can jump to any part. And the link to the dog photos is in the description, so you can code along.~

= What Is Deep Learning?
a1 T Here's a dog. How do you know it's a dog?
a2 R Four legs. And something hanging down at the side.
a3 T Like this table with a towel on it?
a4 R Okay. It needs fur. Lots of fur!
a5 T Now it's a carpet. You see the problem. You know a dog when you see one. But you can't write down the rules.~
a6 N For a long time, this was how computers worked. A person wrote the rules, and the machine followed them. That's fine for adding up a bill. But it fails for things we can't explain ourselves. A face. A voice. A dog.
a7 T Machine learning turns it around. We don't give rules. We give examples. A thousand photos, each one with the right answer written on it. And the machine finds the rules by itself.
a8 R So I'm not following orders. I'm working things out!
a9 T Deep learning is one way of doing that. It uses many tiny workers, called neurons. Let's meet one.~
b1 T This neuron has one job. It decides how much you want to go for a walk. It looks at two clues. Is the sun shining? And is it raining?
b2 T Every clue has an importance. Sun is good news, so it counts plus three. Rain is bad news, so it counts minus four. And you like walks anyway, so you always start with plus one.
b3 T It's a sunny day, with no rain. One means yes, and zero means no. Work it out.
b4 R Sun is one, times three. Three. Rain is zero, times minus four. Zero. Plus my one at the start. That makes four!
b5 T Four is a strong yes. Now a rainy day, with no sun.
b6 R Sun gives zero. Rain is one, times minus four. Minus four. Plus my one. Minus three.
b7 T And here's the important part. When the answer is below zero, this neuron stays silent. It says zero.
b8 R So on a sunny day I shout four. And on a rainy day, I say nothing.~
b9 N And that's a whole neuron. Multiply each clue by its importance. Add everything up. Stay silent if it's below zero. The importances have a name. They're called weights.~
b10 T One neuron is not clever. But put several next to each other, all looking at the same clues, and you have a layer. Then a second layer looks at the answers of the first one. And a third layer looks at the second.
b11 R Like a company. The workers report to a manager, and the manager reports to a bigger manager.
b12 T Good picture. With a photo, the first layer might notice small edges. The next one puts edges together, and notices an ear, or an eye. And the last one says, I think that's a pug.
b13 N The word deep means only this. There are many layers, one after another. So deep learning is learning with many layers.~

= How a Network Learns
c1 R Who chooses the weights? Is there a weight person?
c2 T Nobody chooses them. They start as random numbers, and then the network learns. Here's the smallest example there is. One neuron, with one weight. It guesses how many cups of food a dog needs.
c3 T This dog is size three, and it needs six cups a day. The guess is the weight, times the size. And our weight starts at one.
c4 R One times three. I guess three cups. But the dog needs six. I'm three cups short!
c5 T So the weight is too small. Nudge it up. Try three.
c6 R Three times three is nine. Now it's three cups too many. That is one happy dog.
c7 T Too far. Come back a little. Try two.
c8 R Two times three. Six! The dog is fed, and nothing is left over!~
c9 N Guess. Measure the miss. Nudge the weight. That's all learning is. In a real network it's the same thing, with a million weights. And every one of them gets a tiny nudge, at the same time.
c10 T The size of the miss has a name. The loss. A big loss means very wrong. A small loss means nearly right. And which way should each weight be nudged? The computer works that out for us.
c11 R So I have to be wrong, over and over, until I'm not.
c12 T That's called school.~

= The Project: Name That Breed
d1 T Now, our project. You give the computer a photo of a dog. And it tells you the breed.
d2 N We use a famous collection, called Stanford Dogs. It has twenty thousand, five hundred and eighty photos, of one hundred and twenty breeds. You can download it, and the link is in the description.
d3 N We begin with ten breeds, so that it trains in a few minutes on a normal laptop. Chihuahua. Pug. Beagle. Golden retriever. Labrador. German shepherd. Husky. Malamute. Rottweiler. And Samoyed.
d4 R Wait. The husky and the malamute are the same dog.
d5 T They're not. But remember that you said that. It's going to come back.~
d6 N Here's the plan. One, get the photos. Two, split them into three piles. Three, build a small network from zero, and see how it does. Four, borrow a network that already knows how to see. Five, look at the mistakes. And six, try it in the real world. If it survives that, we turn it into an app.
d7 T But first. What does the computer see, when it opens a photo?
d8 R A dog?
d9 T Numbers. Let's zoom in. A photo is a grid of little squares, called pixels. And every pixel is a number, from zero for black, up to two hundred and fifty five for the brightest.
d10 T A colour photo has three of these grids. One for red, one for green, and one for blue. And we'll use photos that are one hundred and sixty pixels wide, and one hundred and sixty high.
d11 R One sixty, times one sixty, times three. That's seventy six thousand, eight hundred numbers! For one dog!
d12 T So that's our real question. How do you get from seventy six thousand, eight hundred numbers, to one word?~

= Pause: Why Deep Learning?
e1 T Let's pause the project here. There are many ways to teach a machine. So why pick deep learning? Always ask that question, because sometimes it's the wrong choice.
e2 R Fine. We do it my way first. I'll write the rules by hand. Watch me.
k1 R Rule number one. Pointy ears means husky. You there! Husky!
k2 T That's a cat.
k3 R Rule number two. Pointy ears, and it's not a cat!
k4 T And how does the computer know that it's not a cat?
k5 R I need a rule for cats.~
e3 N That road never ends. The dog turns its head. It lies down. It stands in the shade. And every photo needs a new rule. So writing rules by hand is out.
e4 T Second idea. Machine learning, but the simple kind. We give all the pixel numbers straight to a classic model, and let it find the pattern.
e5 T Here's why that's hard. This is a row of six pixels. They're all bright, except for one dark one. That's the nose. And now the dog moves one step to the right.
e6 R The nose is in another box! But it's still the same nose!
e7 T To you, it is. But a simple model has learned that box three is the important one. The dog moves, and the model is lost.~
e8 N So we tested it. Same ten breeds, same photos. First, somebody lazy, who always says pug. Twelve percent right. Then, nearest neighbours. Seventeen. Logistic regression. Twenty five. And a random forest, with four hundred trees. Twenty eight percent.
e9 R So the best one is still wrong about seven dogs out of ten.
e10 T And what was missing? Nobody told those models what to look for. Edges. Ears. A nose. For many years, people wrote clever programs by hand, just to find things like that in a photo.
e11 N That's what makes deep learning different. The layers learn what to look for. They find their own edges, and their own ears, straight from the examples. And what a network has learned to see, can be used again for another job. Remember that second part. It's going to save our project.~
e12 T But let's be fair. When is deep learning the wrong choice? If your data is a table, with things like age and price, a forest is often just as good, and much faster. If you only have a few examples, a big network will just memorise them. And if you must explain every decision, a simple model is easier.
e13 R So deep learning is for pictures, sound and language. Things where nobody can write the rules.
e14 T Exactly. And photos of dogs are a perfect job for it. Now let me show you what those layers really do.~

= The Circle Experiment
f1 T Let's leave the dogs for a moment, and take something we can draw. Scikit-learn has a small dataset built in, called make circles. Three hundred dots, in two colours.
f2 T Orange dots in the middle. Blue dots around them. And the job is simple. I show you a place on the board, and you tell me the colour.
f3 R Easy. The middle is orange, and the outside is blue.
f4 T Easy for you. But a network without hidden layers can only do one thing. It draws one straight line. Orange on this side, blue on that side. Go on, try it.
f5 R Like this? No. Like that? No! Wherever I put it, there are blue dots on both sides!
f6 N We trained one anyway. Then we tested it on ninety dots it had never seen. Forty seven percent right. With two colours, you get about fifty by tossing a coin.
f7 R I lost against a coin.~
f8 T So let's add layers. Two layers, with sixteen neurons each. But I'll change one thing. These neurons never stay silent. They only multiply and add.
f9 N Now we have three hundred and thirty seven weights. Before, we had three. And the result is forty eight percent.
f10 R All that work, for one percent?
f11 T Let's see why, with small numbers. The first layer multiplies by two. The second layer multiplies by three. I put in a one. What comes out?
f12 R One times two is two. And two times three is six.
f13 T Now I put in a five.
f14 R Ten. And then thirty. Hey. That's just times six!
f15 T There it is. Times two, and then times three, is the same as times six. Two straight layers make one straight layer. You can stack a hundred of them, and you still only have one straight line.~
f16 T So we need something that isn't straight. And you've seen it already. It's the neuron that stays silent below zero.
f17 N That little rule is called ReLU. Below zero, the answer is zero. Above zero, the number comes out unchanged. On a chart it's flat, and then it goes up. It's a line, with one bend in it.~

= How a Layer Bends Space
g1 T Let's use that bend, by hand. Here are three dots in a row. Blue at minus two. Orange at zero. And blue at plus two. Find one cut that puts orange on one side, and blue on the other.
g2 R Here? There's a blue on the wrong side. Here? The same problem. It can't be done!
g3 T Not with one cut. So let's use two neurons. The first one just repeats the number. But it stays silent below zero.
g4 R Minus two. Silent, so zero. Then zero stays zero. And plus two gives two.
g5 T The second neuron flips the sign first. Minus becomes plus, and plus becomes minus. Then it does the same thing.
g6 R Minus two becomes two. Zero is still zero. And plus two becomes minus two. Silent. Zero.
g7 T Now add the two neurons together, for every dot.
g8 R Blue gives two. Orange gives zero. And blue gives two.
g9 T So where's your cut now?
g10 R At one! Everything above one is blue, and everything below is orange! It works!~
g11 N Look at what happened. The cut is still straight. But the layer folded the line in the middle, like a strip of paper. And after the fold, one straight cut was enough. That's what layers do. They bend the space.~
j1 T Now back to the circles, with real training. One ReLU neuron. One bend.
j2 R Sixty six percent! I beat the coin!
j3 T Two neurons.
j4 R Seventy two! It looks like a slice of pizza.
j5 T Three neurons.
j6 R It's a box! It closed the shape! Ninety nine percent!
j7 N One line can't go around anything. But three neurons, working together, can fold a fence around the orange dots. That's only thirteen weights. And before, three hundred and thirty seven weights without a bend couldn't do it.
j8 T And with two layers of sixteen neurons, the corners become round.
j9 R That's the same size as the one that got forty eight percent!
j10 T The same neurons. The same number of weights. The only difference is the bend.~
l1 N Here's that network again, as a landscape. Where you stand is the place of the dot. And the height is how sure the network is, that it's orange.
l2 R I'm standing on a hill that I learned!
l3 N It pushed the middle up, and kept the outside down. Now one flat cut through the hill separates the two colours. And that hill is built from nothing but small bends.~
j11 N In Python, it's short. Make circles gives us the dots. Then comes a model with two hidden layers. Dense means that every neuron looks at every clue. Activation ReLU is the bend. And the last layer, with sigmoid, gives a number from zero to one. That's how sure it is of orange.
j12 N Compile chooses how to nudge, and how to measure the miss. Then we fit, for three hundred rounds, and test on new dots. Ninety nine percent.
j13 T Now remove the activation from those two layers, and you're back at forty eight.
j14 R One small word. And that's the whole secret?
j15 T It's a big part of it. And here's why I showed you this. Huskies and pugs are also dots. Only not on a flat board, but in a space with seventy six thousand directions. And there, the breeds are all tangled up. So the layers keep bending that space, until simple cuts can separate them.~

= Eyes Made of Numbers
m1 T Back to the dogs. We know that layers bend. But a photo needs one more trick. Remember the nose that moved one step?
m2 R It broke everything.
m3 T So we don't give every pixel its own weight. We take a small window, only three numbers wide, and slide it over the photo. The same window, everywhere.
m4 T Here's a row of pixels. Three dark ones, and then three bright ones. Zeros and nines. And here's my window. Minus one, zero, and plus one.
m5 T Put it at the start. Multiply each pair, and add them up.
m6 R Everything is dark. Zero, zero, zero. I get zero.
m7 T Slide it one step.
m8 R Minus one times zero is zero. Zero times zero is zero. One times nine is nine. Nine!
m9 T One more step.
m10 R Zero, zero, and nine. It's nine again!
m11 T And at the end, where everything is bright?
m12 R Minus nine, plus zero, plus nine. That's zero!
m13 T So you get zero in the dark part, and zero in the bright part. But you get nine exactly where dark meets bright. What did you build?
m14 R It finds edges! My window is an edge detector!~
m15 N This is called a convolution. It's a big word for, slide a small window, multiply, and add. Most windows are three by three. And here's a cartoon dog, after windows like ours went over the whole picture. Only the outlines light up.
m16 T And if the dog moves to the right, its edges move with it. The window still finds them, because the same window looks everywhere.
m17 R So the nose problem is solved!~
m18 T Then we make the picture smaller. We take four neighbours, and keep only the biggest. One, nine, three and two. What do you keep?
m19 R Nine. I always listen to the loudest.
m20 N That's called pooling. The picture becomes half as wide, and half as high. But the strongest signals survive. So the next window sees a bigger part of the dog.
m21 N And then we repeat. Windows, pooling, windows, pooling. The first windows find edges. The next ones find corners, and fur. And later ones can find an eye, a snout, or an ear. Nobody writes those windows by hand. The network learns them, the same way it learned to feed the dog. Guess, measure, nudge.
m22 T A network like this is called a convolutional neural network. C N N, for short.~

= Step 1: Get the Photos
n1 T Time to build. You need Python, and a library called TensorFlow, which brings Keras with it. If your computer is slow, use Google Colab. It runs in your browser, and you can start for free.
n2 N Step one, the photos. Open the link in the description, and download the file called images dot tar. It's about seven hundred and fifty seven megabytes. Unpack it, and you get one folder, called Images. And inside, there's one folder for every breed.
n3 R So the name of the folder is the answer!
n4 T Exactly. That's how many photo projects are organised. One folder for each answer.
n5 N Now we write a list of the ten folders we want. The long number in front is only a catalogue number. The breed comes after the dash.
n6 N Our ten folders had one thousand, four hundred and ninety six photos. Your download may have a few more, so your results will be a little different from ours. That's normal.
n7 T And always look at your photos before you train. Is it really a dog? Is it sharp? Are there two dogs? In these folders you'll find gardens, sofas, people, and dogs in costumes.
n8 R One of them is wearing a crown. I respect that.~

= Step 2: Three Piles
o1 R I have the photos. Can we train now?
o2 T Not yet. Imagine I give you the exam questions today, and the exam is tomorrow. What does your score tell me?
o3 R That I have a good memory?
o4 T And nothing else. So we cut the photos into three piles. The big one is for training. Seventy percent. The network learns from these.
o5 T The second one is the practice exam. It's called validation. Fifteen percent. We look at it while we work, to see how it's going.
o6 T And the third one is the real exam. The test pile. It stays in the safe. We only take it out to give a finished model its mark.
o7 R One thousand and forty three to learn from. Two hundred and twenty three to practise. And two hundred and thirty for the exam.~
o8 N In Python, we shuffle the names first, because photos that sit next to each other can look alike. Then we cut the list at seventy percent, and at eighty five percent. And every photo is copied into its own pile.
o9 N The number forty two only fixes the shuffle. With the same number, you get the same piles every time.
o10 N Then Keras loads a pile. It reads the folder names, makes every photo one hundred and sixty by one hundred and sixty, and hands them over in groups of thirty two. A group like that is called a batch.
o11 T Why thirty two? Because the network nudges its weights after every batch. One photo is a noisy teacher. Thirty two together are a better one.~

= Step 3: Our First Network
p1 T Now we build a C N N from zero. And you already know all the pieces.
p2 N The photo comes in. One hundred and sixty by one hundred and sixty pixels, in three colours. First we divide by two hundred and fifty five, so that every number is between zero and one. Small numbers are easier to learn from.
p3 N Then sixteen windows slide over the photo, and pooling makes it half the size. Then thirty two windows, and half the size again. Then sixty four windows, and half again.
p4 R So the picture gets smaller, but there are more and more windows.
p5 T Most networks like this do the same. Less and less about where it is. More and more about what it is.
p6 N At the end, there are eighteen by eighteen squares, with sixty four answers each. We put them all in one long row. Then come sixty four neurons with ReLU. And then the last layer. Ten neurons, one for every breed.~
p7 T The last layer is special. Each neuron gives a score to its own breed. And then something called softmax turns the ten scores into percentages. They always add up to one hundred.
p8 R Always? What if I show it something that isn't a dog?
p9 T Then they still add up to one hundred. Remember that one, too.~
p10 N Here it is in Keras. Read it from top to bottom, like a recipe. Rescaling. Windows, pooling. Windows, pooling. Windows, pooling. Flatten makes the long row. Then dense, with sixty four. And the last dense has one neuron for every breed.
p11 N Then we compile. Adam is the one who does the nudging. He's a good first choice. The loss measures the miss. And accuracy is for us humans. It tells us how many are right.
p12 T So, how many weights do you think there are?
p13 R Ten thousand?
p14 T One million, three hundred and fifty one thousand, four hundred and two.
p15 R And right now, they're all random. I have a million random opinions.~

= Training Day
q1 N One line starts it. Fit, with the training pile, the practice exam, and twelve epochs. An epoch is one trip through the whole training pile. For us, that's thirty three batches, so thirty three nudges.
q2 T First, what does the loss mean here? The network says how sure it is of the right breed. If it says ninety percent, the loss is tiny. Zero point one. If it says ten percent, the loss is two point three. And if it says one percent, it's four point six.
q3 R So being wrong is bad. But being wrong and proud is terrible.
q4 T Ten percent is what you say when you have no idea, because there are ten breeds. So at the beginning, we expect about two point three.
q5 N And that's what we got. In epoch one, the loss was two point three, and eleven percent were right. It was only guessing. Now watch.~
q6 R Twenty one percent. Thirty five. Forty four! Fifty six!
q7 R Seventy one! Eighty four! Ninety one! I'm unstoppable!
q8 N Epoch twelve. Ninety nine point eight percent of the training photos are right.
q9 R Frame it! Put it on the wall! Call my motherboard!~
q10 T Wait. Before we call anybody, here's the practice exam. Those are the photos it didn't learn from.
q11 R Why is that line lying on the floor?
q12 T It reached thirty percent early. And then it never got any better. At the end, it's at twenty six.
q13 N And on the real exam, twenty eight percent. That's the same as the random forest, which knows nothing about edges.
q14 R But I had ninety nine point eight.~
q15 T You memorised. There are one thousand and forty three photos, and more than a million weights. That's enough room to remember every single sofa. This is called overfitting.
q16 N Look at the loss on the practice exam, too. First it goes down to two point zero. And then it climbs, up to five point four. Remember, two point three is somebody who has no idea. So this network is worse than that. It's wrong, and very sure about it.
q17 R Wrong and proud.
q18 T So is deep learning bad? No. It's hungry. To learn good eyes from zero, you need a lot of photos, and about one hundred for each breed isn't enough. So we have two choices. Find a million photos. Or find somebody who has already seen them.~

= Step 4: Borrowed Eyes
r1 T If you can play the guitar, how long does it take to learn the ukulele?
r2 R Not long. I already know what strings do.
r3 T That's our plan. There's a network called MobileNet. It was trained on more than a million photos, of one thousand kinds of things. Cars, cups, birds, and a lot of animals.
s1 N Meet the veteran. He has already learned edges, fur, eyes, wheels and leaves. All those lessons are stored in his weights. And anyone can download them.
s2 R Respected sir. May I borrow your eyes?
s3 N We take off his last layer, the one that names the thousand things. We keep the eyes. And on top, we put a new last layer, for our ten breeds.~
r4 T And then we freeze the eyes. That means nobody is allowed to nudge them. Only our new layer learns.
r5 N The whole network has more than two million weights. But only twelve thousand, eight hundred and ten of them are learning.
r6 R So it's much harder to memorise the sofas!
r7 T Right. And this is called transfer learning. A skill moves from one job to another.~
r8 T And there's one more trick against memorising. Every time the network sees a photo, we change it a little. We flip it, like in a mirror. We turn it a bit. Or we zoom in. A flipped pug is still a pug.
r9 R But to me, it's a photo I've never seen before.
r10 N That's called data augmentation. It only happens during training. In the exam, the photos stay as they are.~
r11 N In Keras, the eyes are one line. Weights ImageNet means, send me the trained ones. Include top false means, without the last layer. And trainable false is the freezing.
r12 N Then we stack. Flip, rotate, zoom. A rescaling, because this network wants its numbers between minus one and one. Then the eyes. The average turns everything into one row, of one thousand, two hundred and eighty numbers. Dropout switches some of them off, at random, so the network can't lean on only a few. And then, our ten breeds. Compile and fit are the same as before.
r13 T Ready? The same photos. The same three piles. Eight epochs.~
r14 N After one epoch, the practice exam says eighty three percent.
r15 R After one?!
r16 N Then eighty seven. Eighty nine. And it stays close to that.
r17 N And now the real exam. Our own network got twenty eight percent. With borrowed eyes, it's ninety one.
r18 R Ninety one! I'm standing on the shoulders of a very small giant!
r19 T Two hundred and ten right, out of two hundred and thirty. It took us about a minute and a half, without a graphics card.~
r20 T But one honest note. The Stanford photos come from ImageNet. That's the same big collection that MobileNet learned from. So it has probably seen many of these dogs before, and our exam is a bit too easy. We'll fix that soon, with photos from outside.~

= Step 5: The Husky Problem
t1 T Ninety one percent. Are we finished?
t2 R Yes. Let's eat.
t3 T One number can hide a lot. So let's look at the mistakes. This table has a row for every real breed, and a column for every guess. The diagonal means it was right.
t4 N German shepherds, nineteen out of nineteen. Beagles, twenty five out of twenty five. Rottweilers and Samoyeds, all of them right.
t5 R I'm brilliant. And what's that red square?
t6 T Those are the huskies. Twenty seven huskies took the exam. Thirteen of them were called husky. And twelve were called malamute.
t7 R I told you! It's the same dog!~
u1 T Here they are. The malamute is bigger and heavier, and its eyes are brown. The husky is lighter, and it often has blue eyes.
u2 R From over here, it's the same wolf twice.
u3 N They both come from the snow. They both have a mask on the face, pointy ears, and a bushy tail. And from a photo, it's hard to tell how heavy a dog is. Even people mix them up.~
t8 N So twelve of our twenty mistakes are this one mistake. The model isn't a little bad at everything. It's very good at nine breeds, and it tosses a coin for the huskies.
t9 T This table is called a confusion matrix. Always make one. It tells you what to work on.~
t10 T So what can we do? The borrowed eyes were trained on everything. Cups, cars, and dogs. We can wake up the last few layers, and let them look a bit closer at our dogs.
t11 N This is called fine-tuning. We unfreeze only the last part. And we make the nudges very small, one hundredth of the normal size. Big nudges would destroy what it already knows.
t12 N Eight more epochs. The exam goes from ninety one, to ninety three percent. And the huskies go from thirteen right, to seventeen.
t13 R I'm better!
t14 T A little better. But let's be careful. That's only four more photos, and the practice exam didn't improve at all. So some of this could be luck. What would really help is more photos, of huskies and malamutes.
t15 R More data. It's always more data.~

= Step 6: The Real World
v1 T Now the test that I trust the most. One hundred and fifty two photos that were not in the Stanford collection. People took them of their own dogs, and shared them online.
v2 R Bring them in. I got ninety three!
v3 N Seventy six percent.
v4 R What happened?
v5 T Reality. Strange angles. Bad light. Half a dog. And only four of the seventeen huskies were right. These are not pictures that somebody picked for a collection.
v6 N So remember this. The score on your own test pile is a promise. The score in the real world is the truth. Always collect some photos of your own, and try those too.~
v7 T And now, finally. The flower.
v8 R I've been waiting for this.
v9 T Softmax gives us ten percentages, and they must add up to one hundred. But there's no box for, this is not a dog. So even for a flower, the network has to share one hundred percent between ten breeds. And the Chihuahua got seventy four.
v10 R It's like an exam where every question is, which dog is this? And somebody put a flower in it.
v11 T Exactly. And a photo of a temple was a Chihuahua too, with fifty three percent.
v12 R When in doubt, Chihuahua.~
v13 N Here's a simple repair. If the highest percentage is below eighty, the model says, I'm not sure. The flower is out. The temple is out.
v14 N In the real world photos, it now answers only one hundred and thirteen of them. And eighty seven percent of those answers are right. For the others, it asks for another photo.
v15 R So I answer less often, and I'm wrong less often. I feel wise.
v16 T A better repair is an eleventh folder, called not a dog. Put in flowers, temples, cats and sofas. Because a high percentage doesn't mean that it knows. It only knows the world you showed it.~
v17 N And here's the function for your own photos. It loads one photo, makes it the right size, and asks the model. Then it prints the best three breeds. And if it isn't sure, it says so.
v18 N We gave it a beagle from the exam. Ninety eight percent beagle. Correct.~

= When Your Code Fights Back
y1 T When you try this yourself, something will go wrong. It always does. So here are four classic mistakes.
y2 R I've made all of them. Some of them today.
y3 T Number one. There's no error, but the score is bad. First, check the numbers that go in. MobileNet wants them between minus one and one. So we removed our rescaling line, just to see what happens.
y4 N No red text. No warning. The program ran to the end. And the exam went from ninety one percent, down to thirty.
y5 R One missing line! And nobody told me!
y6 T That's the dangerous kind. So when a score looks too low, take one photo, and print its smallest and its biggest number. Are they what the network expects?~
y7 T Number two. Nudges that are too big. Remember the tiny ones, in fine-tuning? We tried it again, with normal nudges, and with all the layers awake.
y8 N From ninety one percent, down to fifty one. Three epochs were enough to ruin those good eyes.
y9 R You gave the veteran a headache.~
y10 T Number three. Out of memory. Your computer stops in the middle, because the photos don't fit. Make the batch smaller. Sixteen, instead of thirty two. Or make the photos smaller.
y11 T And number four is the strange one. The score is too good. Ninety nine percent, on the first day.
y12 R And that's bad?
y13 T It's suspicious. Maybe some training photos have slipped into the exam. The same photo twice, or two photos taken one second apart. So check your piles, before you celebrate.~

= Step 7: Make It an App
z1 R My friends don't have Python. How do I show them my brain?
z2 T We give it a small web page. There's a free library called Gradio, and it does that in a few lines.
z3 N First, after training, we save the model to a file. From now on, nobody has to train it again. We just load it. And we write down the names, in the same order as the folders.
z4 N Then, one function. It takes a photo, makes it one hundred and sixty by one hundred and sixty, and asks the model. If the best percentage is below eighty, the answer is, I am not sure. Otherwise, it gives back all the percentages.
z5 N And then the page itself. The function, a box for the photo, and a label for the three best answers. Launch gives you an address, and you open it in your browser.
z6 T Now drop in a beagle.
z7 R Ninety seven percent beagle! With buttons and everything!
z8 T And the flower?
z9 R I am not sure.
z10 T I'm so proud of you.~

= All 120 Breeds
w1 R Ten breeds is cute. Give me all of them.
w2 T All right. You only change one thing. The list of folders. The code stays the same, because the last layer counts the breeds by itself.
w3 N We tried it. One hundred and twenty breeds, and more than seventeen thousand photos. We kept the eyes frozen, and skipped the flipping and turning, to save time. Seventy nine percent right. With a blind guess, you'd get less than one.
w4 N And if it may name five breeds, the right one is among them ninety seven percent of the time.
w5 R Some of those terriers are only different by one eyebrow!
w6 T And now you know what to do next. Look at the mistakes.~

= The Whole Story
x1 N Let's put it all together. A neuron multiplies, adds, and stays silent below zero. That silence is a bend. Layers stack the bends, until tangled things can be separated.
x2 N For photos, small windows slide over the picture. They find edges, then ears, then dogs. From zero, our network memorised, and got twenty eight percent. With borrowed eyes, ninety one. After fine-tuning, ninety three. And in the real world, seventy six.
x3 T And the habits matter more than the code. Make three piles. Look at the mistakes. And test it in the real world.~
x4 T Now it's your turn. Choose three things that you can photograph. Three shoes, three fruits, or three leaves. Take fifty photos of each, put them in three folders, and change the list. Then tell us in the comments what you chose, and how many percent you got.
x5 R And tell us which animal we should do next. Anything but huskies.
x6 N If you want to see something again, the timeline under the video takes you straight to it. Thank you for watching.~
x7 R Am I conscious yet?
x8 T Robot. What's this?
x9 R I am not sure. But it's very calm.~~
"""
WHO = dict(N='NAR', T='TEACHER', R='MODEL')
def spoken(t):
    for a, b in SAY.items(): t = t.replace(a, b)
    return t
def lines(extra=.42):
    out, n = [], 0
    for raw in TEXT.strip().split('\n'):
        raw = raw.strip()
        if not raw: continue
        if raw[0] == '=': n += 1; out.append(('ch%d' % n, 'CARD', raw[2:], None, 0)); continue
        i, w, t = raw.split(' ', 2); gap = extra                      # a little silence after every line, so it can sink in
        while t.endswith('~'): t = t[:-1]; gap += .6
        out.append((i, WHO[w], t, spoken(t) if spoken(t) != t else None, gap))
    return out
