# Machine Learning, Part 3 (v3): How a Neural Network Works, Step by Step

Channel: The Code Artist. Preview length about 13.4 minutes (final length depends on the Edge TTS audio).

Voices: NARRATOR = en-US-GuyNeural, ROBOT = en-GB-RyanNeural (-6%), TEACHER = en-US-EmmaNeural (-2%)

Every number on screen is computed in video.py.


## One Neuron

A neural network is built from one simple part, copied thousands of times: an artificial neuron. Today, our teacher shows the robot how it works, one small step at a time.

> ROBOT: "Small steps. I like small steps."

> TEACHER: "A neuron is a tiny decision maker. Let's make it decide something. Should you go to a party tonight?"

> ROBOT: "Always yes!"

> TEACHER: "Not so fast. First it needs facts, written as numbers. Is your best friend going? Yes, so we write one. Is it raining? Yes, also one."

> TEACHER: "Next, each fact gets a weight. A weight says how much that fact matters. Your friend going matters a lot, so plus three. Rain is bad news, so minus two."

> ROBOT: "So a big weight means I care a lot. And a minus weight pushes me to stay home?"

> TEACHER: "Exactly! Now multiply each fact by its weight. One times three?"

> ROBOT: "Three."

> TEACHER: "One times minus two?"

> ROBOT: "Minus two."

> TEACHER: "Now add them up."

> ROBOT: "Three plus minus two. That's one!"

> TEACHER: "Last, add the bias. That's your mood about parties, before any facts. Yours is minus a half."

> ROBOT: "One minus a half. Zero point five."

> TEACHER: "Is it above zero?"

> ROBOT: "Yes! So I go!"

That's all a neuron does. Multiply each input by its weight. Add everything up. Add the bias. Then decide.


## The At Sign

In Python, the NumPy library does that whole multiply and add with one symbol: the at sign. Here is the same neuron in code.

> TEACHER: "x is the list of facts. w is the list of weights, in the same order. The at sign pairs them up, first with first, second with second. It multiplies each pair, then adds the results."

> ROBOT: "One times three, plus one times minus two. One. Then plus the bias. Zero point five!"

This pair up, multiply and add move is called a dot product. It is the most common operation in deep learning. Every neuron does it, every time.

> ROBOT: "Wait. Do the two lists have to be the same length?"

> TEACHER: "Yes! Every fact needs exactly one weight. Two facts, two weights."


## Many People at Once

> TEACHER: "Now, four different people want to use the same neuron. Each person has their own facts."

Stack their facts into a table, one row per person. Each row has two numbers: friend going, and raining. In maths, a table of numbers is called a matrix.

> TEACHER: "Now do the same dot product with each row. Start with row one."

> ROBOT: "Row one. One times three, plus zero times minus two. Three!"

> TEACHER: "Row two."

> ROBOT: "Zero times three, plus one times minus two. Minus two."

Row three gives one. Row four, no friend and no rain, gives zero. Add the bias to each, and you get four answers, one per person.

In code, that is one line: capital X, at, small w. The at sign slides the weights down the table, row by row. That is why we use matrices. One instruction handles every example at once, and computers are very fast at it.

> ROBOT: "Four parties decided in one go. I'm very efficient."


## Many Neurons at Once

> TEACHER: "One neuron makes one decision. A layer has many neurons, each with its own weights. Let's add a second neuron that cares about different things."

Neuron one has weights three and minus two. Neuron two has weights minus one and four. Write each neuron's weights as a column, and put the columns side by side. Now the weights are a matrix too: two rows, two columns.

> TEACHER: "Same move as before. The facts go across. Each column goes down. Multiply the pairs and add."

> ROBOT: "Facts with column one: three, minus two. That's one. Facts with column two: minus one, plus four. That's three!"

One person in, two neurons, two answers. Each column is one neuron, and each answer is that neuron's score.

> TEACHER: "Here is the rule that keeps it working. The number of facts in a row must match the number of weights in each column."

> ROBOT: "Two facts, two weights. The shapes have to match!"

Four people with two facts each is a four by two matrix. Times a two by two weight matrix, and the inside twos match. You get four by two: four people, two neuron scores each. If the inside numbers don't match, NumPy stops with an error, so checking shapes is the first thing to do when your code breaks.


## Straight Lines Are Not Enough

> TEACHER: "So far, every neuron only multiplies and adds. On a graph, that always makes a straight line."

Here is data where a straight line is useless. Blue dots in the middle, orange dots in a ring around them. Real data is often curved and messy like this.

> ROBOT: "I'll draw a line. Hmm. This way? That way? No line works!"

We trained a straight line model on it anyway. It got only a third of the test points right. Worse than guessing, because no straight line can cut a circle.

> ROBOT: "Then I'll stack more layers!"

> TEACHER: "Try it. But with only multiply and add."

A network with eight hidden neurons and no bend scored twenty nine percent. Still a straight line. Here's why. Multiply by one weight matrix, then by another, and it gives exactly the same answer as multiplying by one combined matrix. Fourteen, and fourteen. Stacking straight lines just makes another straight line.

> ROBOT: "So all those layers were useless?"

> TEACHER: "Not once every neuron gets a bend. A bend makes the network nonlinear, and that's what lets it curve."


## The Bend

> TEACHER: "The most popular bend is called ReLU. If a number is negative, turn it into zero. If it is positive, leave it alone."

> ROBOT: "Like a nightclub bouncer! Negative numbers stay outside."

> TEACHER: "Ha! Exactly. In code, it's just the maximum of zero and the score."

Watch what bends can do. One ReLU is a flat line with one corner. Add a few of them, each with a corner in a different place, and you can build a curve. Many neurons, many corners, any shape you need. That is nonlinearity.

Same network, same ring data, now with a ReLU on every hidden neuron. One hundred percent of the test points right. The boundary wraps around the middle.

> ROBOT: "From a third to a hundred percent. Just by bending!"

> TEACHER: "That's the secret ingredient. No bend, no curves."


## A Network by Hand

> TEACHER: "Let's run a whole tiny network by hand. New party rule: you go only if exactly one of your two friends goes."

> ROBOT: "Why not both?"

> TEACHER: "They just broke up."

> ROBOT: "Oh. Awkward."

One neuron cannot learn this rule. It needs a hidden layer with two neurons. To keep the hand maths easy, we use the simplest bend: if the score is above zero, output one. Otherwise, zero.

> TEACHER: "Hidden neuron one has weights one and one, and bias minus a half. It means at least one friend goes. Hidden neuron two has weights minus one and minus one, and bias one and a half. It means not both."

> TEACHER: "Try friend A yes, friend B no. So the facts are one and zero."

> ROBOT: "Neuron one: one plus zero, minus a half. Zero point five, above zero, so one. Neuron two: minus one, minus zero, plus one and a half. Zero point five. Also one."

> TEACHER: "The output neuron has weights one and one, and bias minus one and a half. It only fires when both hidden neurons are on."

> ROBOT: "One plus one, minus one and a half. Zero point five. It fires. I go!"

> TEACHER: "Now both friends go. One and one."

> ROBOT: "Neuron one: two minus a half, so one. Neuron two: minus two plus one and a half. Minus a half, so zero. Output: one plus zero, minus one and a half. Below zero. I stay home."

That's a forward pass. The facts flow forward, layer by layer, and each layer does the same three things: multiply, add, bend. In code, each layer is one line. Run all four cases, and out comes zero, one, one, zero. Exactly the rule.


## Guess, Check, Nudge

> ROBOT: "But you chose all those weights. How does a network find them by itself?"

> TEACHER: "It guesses, checks how wrong it was, and nudges every weight a little. Then does it again, and again."

To nudge smoothly, training uses a soft squash called the sigmoid. It turns any score into a probability between zero and one. Take one neuron with every weight at zero. The facts are one and one. The right answer is yes, one.

> TEACHER: "All weights are zero, so the score is zero. And the sigmoid of zero is zero point five. A fifty fifty guess."

> ROBOT: "Error is guess minus answer. Zero point five minus one. Minus a half."

> TEACHER: "Now the nudge. Each weight changes by the learning rate, times the error, times its own input. And we subtract it, so we move against the error."

> ROBOT: "Weight one: zero, minus one times minus a half times one. Plus a half! Weight two, the same. And the bias goes up by a half too."

Now the next guess for one and one is higher. Repeat this for every example, a thousand times, and the weights settle. A neuron learning the AND rule ends with both weights at seven point four, and a bias of minus eleven.

In code, the nudge for every weight and every example is one line, using X dot T. T means transpose. It flips the table, so rows become columns. Now each row holds one fact, across all the examples. The at sign multiplies each fact by its example's error and adds them up. One total nudge per weight.

> ROBOT: "Flip the table, so each weight sees all of its own inputs. Got it!"


## Passing the Blame Back

> ROBOT: "With a hidden layer, how do the hidden neurons know their error? They never see the answer."

> TEACHER: "Like a football coach after a goal. Rewind the video, and share the blame backwards, along the same passes that led to the goal."

> ROBOT: "Why am I always the goalkeeper?"

Here is a real untrained network. The facts are yes and no. The answer is one. It guesses fifty eight percent. The blame at the output is the guess minus the answer: minus zero point four two.

> TEACHER: "Now send that blame back down each wire. Each hidden neuron gets the output's blame, times the weight on its wire."

> ROBOT: "Wire one is one point eight. Minus zero point four two times one point eight. Minus zero point seven five!"

> TEACHER: "And neuron two? Check its ReLU. Its score was negative, so it was switched off."

> ROBOT: "Switched off means it didn't affect the guess. So zero blame!"

That's backpropagation. In code, the blame comes back through W2 dot T: the same weights, transposed, so the blame flows from the output back to each hidden neuron. Then the ReLU check zeroes the blame for any neuron that was off.

> ROBOT: "Forward uses the weights. Backward uses them flipped. Same wires, opposite direction."


## Watch It Learn

Here is the full training loop, and now you know every line. Forward through the hidden layer with a bend. Forward through the output. Measure the blame. Send it back. Nudge the weights. Repeat three thousand times.

On the ring data, watch the boundary. Round zero, a random guess. Round fifty, a blob. Round three hundred, a circle forms. By three thousand, every test point is right.

> ROBOT: "I learned a circle!"

> TEACHER: "And nobody ever told you the word circle."


## Layers or Bends?

So here is a question. If stacking straight lines only gives a straight line, is the real hero of deep learning the layers, or the bends?

In part four, we teach networks to see pictures, with sliding filters called convolutions.

> ROBOT: "Am I conscious yet?"

> TEACHER: "No. But you can do a forward pass by hand!"

> ROBOT: "I'll take it."


## Title
Neural Networks by Hand: Every Step, Then the Code (ML Part 3)

## Description
A neuron decides whether to go to a party, and we work out every step by hand: the dot product, a table of examples times the weights, a layer as a weight matrix, why shapes must match, why straight lines fail on curved data, how a ReLU bend fixes it, a full forward pass, guess-check-nudge learning, what transpose does, and backpropagation. Each step is then shown in NumPy with real numbers.

If stacking straight lines only gives a straight line, is the real hero of deep learning the layers or the bends?

Chapters: run "python video.py chapters" after making the voice.

## Thumbnail idea
The robot at the chalkboard holding chalk next to a flipping table with "X.T" on it, big text "BY HAND".