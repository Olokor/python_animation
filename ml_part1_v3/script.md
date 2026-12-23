# Machine Learning, Part 1 (v3): How A Machine Learns, Step By Step

Preview length about 8.1 minutes (final length depends on the Edge TTS audio).

Voices: NARRATOR = en-US-GuyNeural, ROBOT = en-GB-RyanNeural (-6%), TEACHER = en-US-EmmaNeural (-2%)


## Rules or Examples

Normal programs follow rules that a person wrote. Machine learning is different: the computer finds the rules by itself, from examples. Today our teacher shows the robot how, one step at a time.

> ROBOT: "Rules are easy. I'll just write them."

> TEACHER: "Then write me the rules for a ripe mango."

> ROBOT: "Easy. If it's yellow, it's ripe."

> TEACHER: "Some ripe mangoes stay green."

> ROBOT: "Then, if it's soft, it's ripe."

> TEACHER: "A bruised mango is soft too."

> ROBOT: "Then, if it's soft, and yellow, and not bruised, and... this could take forever."

> TEACHER: "Exactly. So machine learning flips it around. Instead of rules, we give the computer lots of examples, each with the right answer. It works out the rules by itself."

A computer scientist named Arthur Samuel gave this idea its name, machine learning, in 1959. His checkers program got better by replaying games from an expert's guide, with nobody typing in the best moves.


## Data Is a Table

> TEACHER: "Every example goes into a table. Let's try to predict apartment rent."

> TEACHER: "Each row is one apartment. A row is called a sample. Each column describes it: the number of rooms, and the distance to the station. Those columns are called features."

> ROBOT: "Rows are things. Columns are facts about them."

> TEACHER: "Perfect! And the column we want to predict, the rent, is called the label."

> ROBOT: "The label is the answer column."

Real tables are messy. A missing value here. A one room flat listed at three thousand square metres there. Cleaning this up is a big part of the job.

> ROBOT: "Three thousand square metres? A palace!"

> TEACHER: "A typo palace. We fix it before training."

In Python, the pandas library holds tables like this. One line picks out the feature columns, called capital X. Another picks out the label, called small y.


## Everything Becomes Numbers

> ROBOT: "What if a feature is a word, like the city?"

> TEACHER: "Computers only understand numbers, so everything gets turned into numbers."

> TEACHER: "A city becomes a row of switches, one per city. Paris, Tokyo, Lagos. The right switch is one, and the others are zero."

> ROBOT: "So Tokyo is zero, one, zero!"

> TEACHER: "Yes! That's called one hot encoding."

A photo becomes numbers too. It's a grid of tiny squares called pixels, and each pixel is three numbers: how much red, green and blue, each from zero to two hundred and fifty five.

> ROBOT: "So a selfie is just a very big table of numbers."

> TEACHER: "A very, very big table. Exactly."

Some names you'll hear. One number is a scalar. A list of numbers is a vector. A table is a matrix. And a stack of tables, like the red, green and blue layers of a photo, is a tensor.


## A Model Is a Line

> TEACHER: "Now let's predict rent. We'll keep it simple, with one feature: the number of rooms."

Three apartments. One room rents for two hundred dollars a week. Two rooms, four hundred. Three rooms, five hundred. On a graph, that's three dots.

> TEACHER: "The simplest model is a straight line. Rent equals w times rooms, plus b. w is the weight: how steep the line is. b is the bias: where the line starts."

> ROBOT: "Let me guess. w is one, and b is one."

> TEACHER: "Good first guess. Now predict the rent for one room."

> ROBOT: "One times one, plus one. Two!"

> TEACHER: "Two rooms?"

> ROBOT: "Two times one, plus one. Three."

> TEACHER: "And three rooms?"

> ROBOT: "Three plus one. Four."

In NumPy, w times x multiplies every number in the list at once, so one line predicts all three apartments. Two, three, four.


## How Wrong Is It?

> TEACHER: "So, how good is your line? Compare each guess with the real rent."

> ROBOT: "Two versus two. Perfect! Three versus four, off by one. Four versus five, off by one."

> TEACHER: "Those differences are called errors. Guess minus answer. Now square each one."

> ROBOT: "Zero squared is zero. Minus one squared is one. Minus one squared is one."

> TEACHER: "Why square? So minus errors and plus errors can't cancel out, and big mistakes count extra."

> TEACHER: "Now take the average."

> ROBOT: "Zero plus one plus one is two. Divided by three. Zero point six seven."

That number is the mean squared error, called the loss. One number that says how wrong the whole model is. Training has one goal: make the loss smaller. In code, it's one line.


## Which Way Is Downhill?

> ROBOT: "So how do I make the loss smaller? Just guess again?"

> TEACHER: "Try a tiny nudge. Make w a little bigger, one point zero one, and check the loss again."

> ROBOT: "Zero point six three. It went down!"

> TEACHER: "So a bigger w is the right direction. How fast the loss changes when you nudge a weight is called the slope, or the gradient."

Picture the loss as a hill, and you're standing on it at night during a power cut. You can't see the bottom, but you can feel which way the ground tilts under your feet. The gradient is that tilt. Step the other way, downhill.

There's a formula for the tilt, so you don't have to test nudges. For w, it's two times the average of error times input. Here, that's minus three point three.

> ROBOT: "Minus means the loss goes down as w goes up. So w should go up."

> TEACHER: "And how big a step? That's called the learning rate. Let's use zero point one. New w equals old w, minus learning rate times gradient."

> ROBOT: "One, minus zero point one times minus three point three. One point three three!"

Do the same for b, and the loss drops from zero point six seven to zero point zero nine, in a single step. That's gradient descent.


## Step Size Matters

> TEACHER: "Now, repeat it. Start from zero, and take two hundred steps."

Watch the line swing into place, while the loss falls from fifteen to almost zero. The best line has w equal to one point five, and b equal to zero point six seven.

> ROBOT: "I trained a line!"

> TEACHER: "Now, what if the learning rate is too big? Try zero point three."

Each step jumps over the valley and lands higher than before. Fifteen. Then eighty one. Five steps in, nearly seventy thousand. The numbers explode, until the computer just says NaN. Not a number.

> ROBOT: "My line flew off the board!"

> TEACHER: "Too small is slow. Too big explodes. Picking the learning rate is part of the job."

Settings you choose yourself, like the learning rate, are called hyperparameters. And with millions of rows, each step uses a small random batch of rows instead of all of them. One full pass through every row is called an epoch.


## The Line's Limit

> ROBOT: "So can a line learn anything?"

> TEACHER: "Look at this fruit data. Ripe and unripe, curled around each other like two moons."

> ROBOT: "This way? That way? No line works!"

No straight line can split them. In part two, we try models that don't draw lines at all: neighbours, trees and forests.

> ROBOT: "Am I conscious yet?"

> TEACHER: "No. But you can do gradient descent by hand!"

> ROBOT: "I'll take it."


## Title
How a Machine Learns: Lines, Loss and Gradient Descent by Hand (ML Part 1)

## Description
Machine learning from zero: why rules fail and examples win, data as a table (samples, features, labels), turning words and photos into numbers, a straight-line model, errors and mean squared error, the nudge test, the gradient, the learning rate and gradient descent. Every step is done by hand on the board, then in Python with real numbers.

Too small a learning rate is slow, too big explodes. What learning rate would you try first, and why?

Chapters: run "python video.py chapters" after making the voice.

## Thumbnail idea
The robot at the board next to a hill with an arrow pointing downhill, big text "BY HAND".