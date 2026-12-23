# Machine Learning, Part 3: Neural Networks

Channel: The Code Artist. Preview length about 7.9 minutes (final length depends on the Edge TTS audio).

Voices: NARRATOR = en-US-GuyNeural, MODEL (robot) = en-GB-RyanNeural, TEACHER = en-US-EmmaNeural (+10%)

All results are real: a numpy network (2 inputs, tanh hidden layer, sigmoid output) trained in video.py on XOR and on make_moons(300, noise=0.32, random_state=1).


## The Machine That Would Walk

July 1958. The United States Navy invites reporters to watch a computer learn.

The machine is an IBM 704, a five-ton computer the size of a room. It is fed punch cards marked on the left or on the right. After fifty tries, it teaches itself to tell them apart.

The psychologist behind it, Frank Rosenblatt, calls his idea the perceptron. The next day, the New York Times reports that the Navy expects it to walk, talk, see, write, reproduce itself and be conscious of its existence.

> MODEL: "Am I conscious of my existence?"

> TEACHER: "You're conscious of your battery level. That's a start!"

> MODEL: "Eighty percent. I feel fantastic."

From sorting cards to walking and talking is quite a leap. So what was really inside the perceptron? And why did the idea nearly die before it ever worked?


## One Neuron, One Party

A perceptron is one artificial neuron. Let it decide whether you go to a party tonight.

Facts come in as numbers. Is your best friend going? One. Is it raining? One. Each fact gets a weight, how much you care. Your friend counts plus three. Rain counts minus two.

Add them up, plus a bias, your general mood about parties. Say, minus a half. If the total is above zero, the neuron fires. You go.

> MODEL: "Plus three, minus two, minus a half. Plus a half. I'm going!"

> TEACHER: "Take an umbrella!"

Learning means nudging those weights every time it guesses wrong. That is what the 1958 machine did with its cards. On a graph, it is the straight line from part one, with a yes or no at the end.


## The Party Problem

Now a harder rule. You go if exactly one of your two friends goes. Not both. They just broke up, and you are not sitting through that.

> MODEL: "Awkward."

Put the four cases on a grid. Neither friend goes, stay home. Only one goes, you go. Both go, stay home. This rule is called exclusive or, XOR for short.

Now draw one straight line with both go cases on one side. You can't. We trained a single neuron on these four points. It got stuck at fifty percent. A coin flip does that.

> MODEL: "I tried every line. Every single line!"

In 1969, Marvin Minsky and Seymour Papert published a book called Perceptrons. With careful math, it showed what a single layer like this can never learn.

Interest and funding for neural networks dropped for years. Historians still argue about how much the book caused it, but the cold spell got a name. The AI winter.

> MODEL: "It is very cold in here."

> TEACHER: "Wear a layer. Actually, wear two!"


## Add a Layer

That joke is the answer. Minsky and Papert knew that stacking neurons in layers could get past these limits. Nobody had a good way to train the middle.

Put a hidden layer between the input and the output. Each hidden neuron draws its own line. The output neuron combines them.

For XOR, two hidden neurons are enough. One line cuts off one corner. The other line cuts off the opposite corner. The go zone sits in the band between them.

Each neuron also needs a bend, called an activation function. A popular one, ReLU, works like a nightclub bouncer. Negative numbers stay outside as zero. Positive numbers walk in unchanged. Without a bend, any stack of layers squashes back into one straight line.

> MODEL: "So every layer needs a bouncer."

> TEACHER: "Exactly. And you look great in those glasses."

We trained this tiny network on XOR six times, from six random starts. Three times it solved all four cases. Three times it got stuck in a dip, like the local minimum from part one. Training still has a little luck in it.


## Rewind the Tape

But with many layers, how does each weight know which way to move? The output can see its own mistake. The hidden neurons can't.

Think of a football coach after her team concedes a goal. She rewinds the video. The goalkeeper gets some of the blame. Then the defender who lost the ball. Then the midfielder whose pass was short. Each share depends on the plays that came after it.

That is backpropagation. Start at the error, move backwards one layer at a time, and use the chain rule from calculus to share out the blame. In 1986, David Rumelhart, Geoffrey Hinton and Ronald Williams published it in Nature. Their big claim: the hidden units learn useful features on their own.

> MODEL: "Nobody tells the middle what to look for?"

> TEACHER: "Nobody! It figures it out from the blame."

Here is a whole network in plain NumPy. Forward pass. Measure the loss. Backward pass. Nudge the weights. Repeat three thousand times.


## Watch It Learn

Back to the two moons from part two. Eight hidden neurons, random weights. At the start, its guesses are noise.

Ten rounds in, a tilt appears. A hundred rounds, it starts to bend. By three thousand, the boundary curls between the moons, and the loss falls from zero point eight to zero point two.

Now look inside. Each of the eight hidden neurons drew its own line. Nobody told them where. Together, they carve the curve.

Score on the hidden test points? Eighty nine percent.

> MODEL: "But the forest got ninety. The neighbours got ninety one!"

> TEACHER: "Right! For two columns of numbers, this is a rocket to buy bread."

So why did neural networks take over? Because most real data isn't two tidy columns. It's millions of pixels, sound waves, words. Nobody can hand pick features for those.


## The Picture Contest

In 2012, a deep network from the University of Toronto, later nicknamed AlexNet, entered the ImageNet challenge. Sort over a million photos into a thousand categories.

It was judged on top five error, how often the right answer wasn't in its five best guesses. It scored fifteen point three percent. The next best entry, twenty six point two.

Its first layer learned edge and colour detectors straight from raw pixels. The kind of features people had spent decades designing by hand.

Looking back, the team recalled that a paper by Yann LeCun's group had been rejected by a leading vision conference, because it used neural networks.

> MODEL: "Rejected? Can I meet the reviewers?"

> TEACHER: "Ha! I think they've met you now."


## Worth the Winter?

So here's the argument. Did one book freeze neural networks for over a decade? Or were they always waiting for faster chips and bigger data, which only arrived much later?

In part four, we open the layers that see. Convolutional networks, and how a machine reads a picture.

> MODEL: "Am I conscious yet?"

> TEACHER: "Not yet. But your battery is full!"


## Title
The 1958 Machine That Was Supposed to Walk (ML Part 3)

## Description
In 1958, a newspaper said the Navy expected a learning machine to walk, talk and be conscious of its existence. Part 3 tells what was really inside: one artificial neuron, the XOR problem that stumped it, the AI winter, hidden layers, backpropagation, and the 2012 picture contest that changed everything. Every network on screen is trained live in NumPy.

Did one 1969 book freeze neural networks for a decade, or were they just waiting for faster chips and bigger data? Tell me which side you are on.

Chapters: run "python video.py chapters" after making the voice.

Facts checked December 2026. Sources: New York Times, "New Navy Device Learns by Doing" (July 8, 1958); Cornell Chronicle on Frank Rosenblatt and the 1958 IBM 704 demonstration; Minsky and Papert, Perceptrons (MIT Press, 1969) and later accounts of its reception; Rumelhart, Hinton and Williams, "Learning representations by back-propagating errors", Nature 323 (1986); Krizhevsky, Sutskever and Hinton, "ImageNet Classification with Deep Convolutional Neural Networks" (NeurIPS 2012; CACM 2017 reprint with prologue).

## Thumbnail idea
The robot frozen in a block of ice holding a sign "50%", big text "THE AI WINTER".