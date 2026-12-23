# Machine Learning, Part 1: From a Checkerboard to Gradient Descent

Channel: The Code Artist. Preview length about 7.8 minutes (final length depends on the Edge TTS audio).

Voices: NARRATOR = en-US-GuyNeural, MODEL (robot) = en-US-AnaNeural, TEACHER = en-NG-EzinneNeural


## The Checkerboard

In 1959, an engineer at IBM published a paper about checkers.

His program ran on the IBM 701, a computer that filled a room.

Arthur Samuel never typed in the best moves. He let the program replay games from an expert's guide to checkers, and adjust itself, game after game.

In 1962, it played a public game against a checkers champion named Robert Nealey. And it won.

> MODEL: "I taught myself checkers."

> TEACHER: "You read a book of other people's games."

> MODEL: "I taught myself to read the book."

In that same paper, Samuel gave the idea a name. Machine learning. So how does a machine get better at something nobody explained to it?


## Rules or Examples

Normal programming is a recipe. You write every step. If the oven is hot, put the bread in.

Now write the recipe for spotting a ripe mango. Yellow? Some ripe ones stay green. Soft? So is a bruised one.

The rules never end. So machine learning flips the deal. You stop writing rules. You show examples, thousands of them, each with the right answer attached, and the program works out the rules.

> TEACHER: "Ripe or not?"

> MODEL: "I have seen four thousand mangoes. Ripe."

> TEACHER: "It is a pawpaw."

Where does this fit? Artificial intelligence is any machine doing something that looks smart. Machine learning is the part that learns from data. Deep learning, coming in part three, is machine learning with very large neural networks.


## A Landlord's Notebook

Learning starts with data, and data is a table. Picture a landlord's notebook in Lagos. Each row is one flat. One row is called a sample.

Each column describes it. Size. Number of rooms. Distance to the bus stop. Those columns are features.

The column you want to predict, the rent, is the label.

Real notebooks are messy. A blank here. Three thousand square metres for a one room flat there. Someone typed an extra zero. Cleaning this up eats a big part of a data scientist's week.

> MODEL: "Three thousand square metres. A palace!"

> TEACHER: "It is a typo."

> MODEL: "A typo palace."


## Everything Becomes Numbers

A computer can't read a mango, a flat or a voice. It reads numbers. So everything gets converted.

A photo is a grid of tiny squares called pixels. Each pixel is three numbers, red, green and blue, each from 0 to 255.

An area like Ikeja or Lekki becomes a row of switches, one per area. The right one is on. The rest are off. That's called one-hot encoding.

One number is a scalar. A list of numbers is a vector. A grid is a matrix. Stack grids, and you have a tensor.

So every flat becomes a list of numbers, which is a point in space. Two features, a dot on a graph. Fifty features, a dot in fifty dimensions. Learning means finding the pattern in where the dots land.

> MODEL: "I can see in fifty dimensions."

> TEACHER: "Can you?"

> MODEL: "No. I just multiply."


## A Line and Its Mistakes

Now we need something that learns from the dots. That's the model. A model is a function. Numbers go in, a guess comes out.

The simplest one is a straight line. Rent equals w times size, plus b. W is the weight, the slope. B is the bias, where the line starts.

W and b are the parameters. Think of them as the salt and pepper in a pot of stew. Training means adjusting them until it tastes right.

So how do we taste a line? We measure how wrong it is. For each flat, take the guess minus the real rent. Square it, so a miss below can't cancel a miss above, and big misses hurt more. Then average them all. That's the mean squared error, our loss.

This idea is older than the light bulb. In 1805, Adrien-Marie Legendre printed it in an appendix to a book about the orbits of comets. He called it least squares.

In 1809, Carl Friedrich Gauss wrote that he had been using it since 1795. Legendre was offended. Historians still argue over who got there first.

> MODEL: "I invented squaring my mistakes."

> TEACHER: "Join the queue. Behind two Europeans and a comet."


## A Hill in a Power Cut

With two parameters, you could try every combination. Modern models have billions. Trying them all would never finish.

So picture the loss as a hill. Every spot on it is one choice of w and b. The height is how wrong you are. The best model sits at the bottom.

Then the light goes off. Power cut. You can't see the valley. You can only feel which way the ground tilts under your feet.

That tilt is the gradient, and it points uphill. So you step the other way. Feel again. Step again. That's gradient descent. Augustin-Louis Cauchy described it in a three page note in 1847.

> MODEL: "Is this the bottom?"

> TEACHER: "Feel the floor."

> MODEL: "It tilts. Not the bottom."

The size of each step is the learning rate. Too small, and you're still on the hill next week. Too big, and you leap over the valley and land higher than you started. Push it far enough and the numbers blow up into NaN. Not a number.

And some dips feel like the bottom but aren't. Those are local minima.

Back to the stew. You don't drink the whole pot to check the salt. You taste a spoonful. Training does the same. It measures the slope on a small random handful of rows, a mini-batch. That's stochastic gradient descent. One trip through every row is an epoch.

In 2014, Diederik Kingma and Jimmy Ba published Adam. It gives every parameter its own step size, and remembers which way it was already moving. Today it's a common default.

Learning rate, batch size, number of epochs. The model doesn't learn those. You set them. They're called hyperparameters.

> TEACHER: "Learning rate?"

> MODEL: "One thousand!"

> TEACHER: "Zero point zero zero one."

> MODEL: "Boring. But it works."


## Old Math, New Name?

Look at what we built. A loss from 1805. A way down the hill from 1847. A name from 1959.

So is machine learning something new? Or old math that finally met fast enough computers?

Keep that question in your pocket, because our straight line has a problem. Give it data that curves, like rent that jumps near the water, and no w and b can fit it.

> MODEL: "It won't bend."

> TEACHER: "Lines don't bend."

In part two, we stop drawing lines. Trees, neighbours, forests. And the trap that catches every model that studies too hard.


## Title
Machine Learning Is Older Than the Light Bulb (Part 1)

## Description
Machine learning got its name in 1959, but its two core tools are much older: least squares from 1805 and gradient descent from 1847. Part 1 builds the foundations from scratch: data, features and labels, turning everything into numbers, a model as a straight line, the loss, and how gradient descent walks downhill to train it.

Is machine learning something new, or old math that finally met fast computers? Tell me which side you are on in the comments.

Chapters: run "python video.py chapters" after making the voice to get exact timestamps.

Facts checked December 2026. Sources: IEEE Computer Society pioneer profile of Arthur Samuel; Jonathan Schaeffer, One Jump Ahead (Samuel vs Nealey, 1962); MacTutor/St Andrews on Legendre (least squares, 1805) and Stigler on the Gauss priority dispute; Lemarechal, "Cauchy and the Gradient Method" (1847); Kingma and Ba, "Adam: A Method for Stochastic Optimization" (arXiv 1412.6980, 2014).

## Thumbnail idea
The robot Model standing on a dark hill with a candle, a big yellow tag "1847" and the words "OLDER THAN THE LIGHT BULB".