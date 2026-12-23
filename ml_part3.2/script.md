# Machine Learning, Part 3 (remake): How a Neural Network Works

Channel: The Code Artist. Preview length about 7.7 minutes (final length depends on the Edge TTS audio).

Voices: NARRATOR = en-US-GuyNeural, MODEL (robot) = en-GB-RyanNeural, TEACHER = en-US-EmmaNeural (+10%)

Every number on screen is computed in video.py: the party neuron, a sigmoid neuron learning AND, two layers collapsing without a bend, a trained 2-2-1 XOR network, one backprop step, and an 8-neuron network on make_moons(300, noise=0.32, random_state=1).


## One Neuron

In 1958, a newspaper said a new learning machine would one day walk, talk, and be conscious of its existence. Inside was a single artificial neuron. So what does one neuron actually do?

> MODEL: "I would like to be conscious, please."

> TEACHER: "Let's start with one neuron. Come to the board!"

> TEACHER: "A neuron takes numbers in. Will your best friend be at the party? Yes, that's a one. Is it raining? Also a one."

> MODEL: "Two ones. Got it."

> TEACHER: "Each input gets a weight, how much it matters to you. Friend, plus three. Rain, minus two. Now multiply and add."

> MODEL: "Three times one, plus minus two times one. That's one!"

> TEACHER: "Now add the bias, your mood about parties in general. Minus a half."

> MODEL: "One minus a half. Zero point five."

> TEACHER: "Above zero, so the neuron fires. You go!"

> MODEL: "I'm going to a party!"

In code, the whole neuron is one line. x holds the inputs. w holds the weights. The at sign multiplies each pair and adds them up. Add the bias, and check if it's above zero. Zero point five. True. Go.


## How a Neuron Learns

> MODEL: "But who chose plus three and minus two?"

> TEACHER: "In real life, nobody. The neuron learns them. Watch."

A simple job. Say yes only when both inputs are yes. That's called AND. Start every weight at zero. Then swap the hard yes or no for a smooth squash called the sigmoid, so the output is a probability between zero and one.

With zero weights, it says fifty percent to everything. It knows nothing yet.

> MODEL: "Fifty percent. I'm keeping my options open."

Each round, measure how wrong every guess is: the guess minus the answer. Then move each weight a little against its share of that error. That's gradient descent from part one, on a single neuron.

After ten rounds, both weights are about a half. After a hundred, about three. After a thousand, seven point four, with a bias of minus eleven. Now it says ninety seven percent for yes and yes, and two percent or less for the rest.

> TEACHER: "See? It found its own weights."

> MODEL: "I did that? I did that!"

Here is the learning loop. Line one makes the guesses. Line two measures the error. Lines three and four nudge the weights and the bias. Repeat a thousand times.


## The Wall

> TEACHER: "New rule. You go only if exactly one of your two friends goes."

> MODEL: "Why not both?"

> TEACHER: "They just broke up."

> MODEL: "Oh. Awkward."

On a grid, the two go cases sit in opposite corners. One neuron can only draw one straight line, and no straight line puts both go corners on the same side. This rule is called XOR. Train a single neuron on it, and it gets stuck at fifty percent.

> MODEL: "Let me try. This way. No, this way! Every single line!"

In 1969, a famous book proved this limit, and money for neural networks dried up for years. People called it the AI winter.

> MODEL: "Why is it snowing in here?"

> TEACHER: "Don't worry. The fix is simple. Add a layer!"


## Add a Layer

> TEACHER: "Put two neurons in the middle. That's a hidden layer. Each one draws its own line, and a third neuron combines them."

We trained exactly that on the four party cases. Here are its real numbers. We write no as minus one, and yes as plus one.

Hidden neuron one switches on when at least one friend goes. Hidden neuron two stays on unless both of them go.

The output fires only when both hidden neurons are on. At least one, but not both. That's XOR.

> MODEL: "So they split the job!"

> TEACHER: "Exactly. Each hidden neuron learned one simple idea, all by itself."

Here's the forward pass in code, for friend A yes, friend B no. Line two runs the hidden layer: both neurons land at zero point nine eight. Line three runs the output: one hundred percent. Go.


## Why Every Layer Needs a Bend

> MODEL: "Why the tanh? Can't we just multiply and add?"

> TEACHER: "Try it. Two layers, no bend."

Push the input through the first weights, then the second, and you get fourteen. Now multiply the two weight matrices together first, and use them as one layer. Also fourteen. Without a bend, any stack of layers is just one straight line in disguise.

> TEACHER: "So every layer needs a bend. A popular one is ReLU. It works like a nightclub bouncer."

> MODEL: "Negative numbers?"

> TEACHER: "Stay outside, as zero."

> MODEL: "Positive numbers?"

> TEACHER: "Walk straight in, unchanged."

> MODEL: "Then I'm the bouncer now."


## Who Gets the Blame?

> MODEL: "How does a hidden neuron know it messed up? It never sees the answer."

> TEACHER: "Like a football team after a goal. The coach rewinds the video and shares out the blame, starting with the last touch."

> MODEL: "Why am I the goalkeeper?"

That's backpropagation, and it uses the chain rule. Take the untrained network, with one friend going. It says eighty nine percent. The answer is one. The blame at the output is the guess minus the answer: minus zero point one one.

Each hidden neuron gets blame in proportion to its weight into the output, scaled by how much its bend can still move. Neuron one gets minus zero point one four. Neuron two is already near its limit, so it gets almost none.

> MODEL: "Neuron two is off the hook!"

> TEACHER: "This round, yes. Every round, the blame is shared again."

In code, two lines pass the blame back, and two lines nudge the weights. Repeat thousands of times, and the hidden neurons end up learning useful features on their own.


## Watch It Learn

Now the two moons from part two. Eight hidden neurons, random start.

> MODEL: "Round zero. It's just guessing!"

Ten rounds, a tilt. A hundred, it starts to bend. By three thousand, it curls between the moons, and the loss falls from zero point eight to zero point two.

> TEACHER: "And look inside. Eight hidden neurons, eight lines. Together they carve the curve."

Test score: eighty nine percent.

> MODEL: "But the forest got ninety. The neighbours got ninety one!"

> TEACHER: "Right! On two columns of numbers, a neural network is a rocket to buy bread."

> MODEL: "So when do I need the rocket?"

> TEACHER: "Pixels, sound and words. Data where nobody can pick the features by hand."


## Rocket or Bicycle?

So, for your next project: reach for a neural network first, or try a simple forest and only upgrade when it falls short?

In part four: networks that see. How a sliding filter turns pixels into features.

> MODEL: "Am I conscious yet?"

> TEACHER: "No. But you just learned XOR!"

> MODEL: "I'll take it."


## Code shown on screen
```python
import numpy as np
x = np.array([1, 1])     # friend going, raining
w = np.array([3, -2])    # how much each one matters
b = -0.5                 # mood about parties
z = x @ w + b            # multiply, add, add bias
print(z, z > 0)

p = 1 / (1 + np.exp(-(X @ w + b)))   # 1. guesses (sigmoid)
error = p - y                        # 2. how wrong
w -= lr * X.T @ error / len(X)       # 3. nudge weights
b -= lr * error.mean()               # 4. nudge bias

x = np.array([1, -1])          # friend A yes, friend B no
h = np.tanh(x @ W1 + b1)       # hidden layer (2 neurons)
p = sigmoid(h @ W2 + b2)       # output neuron
print(h.round(2), p.round(2))

W1 = np.array([[2, -1], [1, 3]])
W2 = np.array([[1], [2]])
x  = np.array([1, 2])
print((x @ W1) @ W2)    # two layers, no bend
print(x @ (W1 @ W2))    # one merged layer

d2 = p - y                         # blame at the output
d1 = (d2 @ W2.T) * (1 - h ** 2)    # blame passed back
W2 -= lr * h.T @ d2                # nudge output weights
W1 -= lr * X.T @ d1                # nudge hidden weights
```

## Title
How a Neural Network Actually Works (Code Included) | ML Part 3

## Description
One neuron decides whether you go to a party. Then it learns its own weights, hits a wall called XOR, and gets past it with a hidden layer. Part 3 explains neurons, activation functions, the forward pass and backpropagation, with every step shown on the board and in NumPy code, using real numbers from a network trained on screen.

For your next project, would you reach for a neural network first, or start with a forest and upgrade only when it falls short?

Chapters: run "python video.py chapters" after making the voice.

Facts checked December 2026: New York Times, "New Navy Device Learns by Doing" (July 8, 1958); Minsky and Papert, Perceptrons (1969); Rumelhart, Hinton and Williams, Nature 323 (1986).

## Thumbnail idea
The robot at the chalkboard in a party hat, a code line highlighted in yellow, big text "1 NEURON".