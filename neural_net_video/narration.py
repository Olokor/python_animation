"""narration.py - every spoken line for both videos. ASCII only.

Pure data, no manim import, so narrate.py can use it on its own.
Spell things the way the voice should say them (X O R, O R, back propagation).
Keys are used by the scenes: self.say("s3_a").
"""

NARRATION = {}

# ---------------------------------------------------------------------------
# LONG FORM: "I Built a Neural Network From Scratch in 29 Lines of Python"
# ---------------------------------------------------------------------------
NARRATION["long"] = {
    # Scene 1 - hook
    "s1_a": "This is a neural network. It starts out knowing absolutely nothing. Watch what happens when it learns.",
    "s1_b": "Under thirty lines of Python. No frameworks. And it solves a puzzle that a single neuron can never solve.",
    "s1_c": "But to get there, I have to show you exactly how it fails first. I am The Code Artist, and this is how we build it.",

    # Scene 2 - the puzzle and the ladder
    "s2_a": "Here is the puzzle. Four points. Each one has two inputs, and each input is either off, or on.",
    "s2_b": "Two of the points are red, and two are blue. A point is red when exactly one input is on. This rule is called X O R.",
    "s2_c": "Our challenge is to teach a network to draw the boundary between red and blue, using nothing but NumPy.",
    "s2_d": "We will climb a ladder with five rungs. Each rung is harder than the last. And one of them is going to break.",

    # Scene 3 - rung 1, one neuron
    "s3_a": "Rung one. A single neuron. It takes two inputs, multiplies each one by a weight, adds a bias, and squashes the result.",
    "s3_b": "The squash is called a sigmoid. Big positive numbers become almost one. Big negative numbers become almost zero. Everything lands between the two.",
    "s3_c": "In code, that is just a few lines.",
    "s3_d": "Right now the weights are random, so this neuron is basically guessing. Look at its answers. Nowhere near the truth.",

    # Scene 4 - rung 2, the loss
    "s4_a": "Rung two. How wrong is the guess? We need one number that measures it.",
    "s4_b": "For every point, take the gap between the guess and the truth, and square it. Then average them all. That number is the loss.",
    "s4_c": "Why square it? A big mistake should cost far more than a small one. And a guess that is too high must not cancel a guess that is too low.",
    "s4_d": "A big loss means very wrong. A loss of zero means perfect. So learning has exactly one job. Make this number smaller.",

    # Scene 5 - rung 3, gradient descent
    "s5_a": "Rung three. How do we make the loss smaller? Picture the loss as a valley. Every possible weight is a spot on the ground, and the height is how wrong the network is.",
    "s5_b": "Put a ball on the hillside. Which way will it roll? Downhill. And the slope under the ball tells us which way that is.",
    "s5_c": "That slope is called the gradient. We nudge the weight a small step against it, then do it again, and again. Downhill is learning.",
    "s5_d": "The size of the step is the learning rate. Too small, and the ball crawls. Just right, and it lands. Too big, and it overshoots, and bounces right out of the valley.",

    # Scene 6 - rung 4, train it, and it breaks
    "s6_a": "Rung four. Let us train it. First, an easier puzzle. O R. A point is red when at least one input is on. Watch the line.",
    "s6_b": "It learns in a blink. The loss drops, and the line slides into place. Easy. Now, the real puzzle. X O R.",
    "s6_c": "Same neuron. Same code. Same learning rate. And look at this.",
    "s6_d": "The loss gets stuck at point two five. The neuron gives up, and says fifty percent for everything.",
    "s6_e": "And this is not a bug. No single straight line can separate these points. Try any line you like. One point is always on the wrong side.",

    # Scene 7 - rung 5, the hidden layer
    "s7_a": "Rung five. The fix is almost embarrassingly simple. Stop using one neuron. Use a small layer of them in the middle, called a hidden layer, and feed their answers into one final neuron.",
    "s7_b": "Each hidden neuron draws its own straight line. The final neuron combines them. Two cuts, working together, can wall the red points off from the blue ones. The boundary bends.",
    "s7_c": "Here are the four hidden neurons from the finished network. Each one cuts the square in its own way. Alone, none of them solves it. Together, they do.",
    "s7_d": "Training needs one more idea. The error has to flow backward. The output works out how much each hidden neuron was to blame, and they adjust. That is back propagation. Blame flows backward, and learning flows downhill.",
    "s7_e": "And here is the whole network. Read it slowly, because nothing is hidden, except the hidden layer.",
    "s7_f": "The top half builds the network. The bottom half is the loop. Forward pass, loss, blame, and a step downhill. Over and over.",

    # Scene 8 - payoff and call to action
    "s8_a": "Time to press run. Same four points. Same learning rate. Watch the loss.",
    "s8_b": "Look at the curve. It sits on that flat plateau at point two five for a while. Then, suddenly, it breaks through. That is the moment the hidden layer finds its two cuts.",
    "s8_c": "And the final answers. Close to zero. Close to one. Close to one. Close to zero. That is X O R, learned from nothing.",
    "s8_d": "Downhill is learning. If you want to see this grow into a network that reads handwritten digits, subscribe, and I will see you in the next one.",
}

# ---------------------------------------------------------------------------
# SHORT: "Why one neuron can't learn XOR" (9:16, about 40 seconds)
# ---------------------------------------------------------------------------
NARRATION["short"] = {
    "sh_a": "This neuron cannot learn one simple rule.",
    "sh_b": "Two inputs. The dot is red when exactly one is on, and blue when both match.",
    "sh_c": "A single neuron can only draw one straight line. Try any line you like. One dot always lands on the wrong side.",
    "sh_d": "The fix is a hidden layer. Now we get more lines, and the space bends around the dots.",
    "sh_e": "Watch it learn from nothing. Red finds red. Blue finds blue.",
    "sh_f": "Under thirty lines of Python, no frameworks. The full build is on my channel. Downhill is learning.",
}
