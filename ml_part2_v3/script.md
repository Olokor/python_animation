# Machine Learning, Part 2 (v3): Neighbours, Trees And Forests, Step By Step

Preview length about 9.5 minutes (final length depends on the Edge TTS audio).

Voices: NARRATOR = en-US-GuyNeural, ROBOT = en-GB-RyanNeural (-6%), TEACHER = en-US-EmmaNeural (-2%)


## Two Kinds of Answers

In part one, the robot trained a line to predict a number. Today, a different kind of question: which group does something belong to?

> TEACHER: "Predicting a number, like rent, is called regression. Predicting a group, like ripe or unripe, is called classification."

> ROBOT: "Regression gives a number. Classification gives a label."

> TEACHER: "Exactly! Here are three hundred fruits. Softness goes across, and colour goes up. Orange dots are ripe. Blue dots are unripe."

> ROBOT: "Are they real fruits?"

> TEACHER: "No, they're made up, so we can see everything. It's a practice dataset called two moons."

> ROBOT: "And no straight line can split the moons. I remember!"


## Keep Some Hidden

> TEACHER: "Before training, we hide some of the fruits. Why do you think we do that?"

> ROBOT: "So I can't cheat?"

> TEACHER: "Right! If we test you on fruits you've already seen, we only measure your memory. So we shuffle them, and hide thirty percent."

Three hundred fruits. Thirty percent of three hundred is ninety. Those ninety are the test set. The other two hundred and ten are the training set. The model learns from the training set, and we grade it only on the test set.

> ROBOT: "Two hundred and ten to learn from. Ninety for the exam."

In scikit-learn, one function does the shuffle and the split. Test size zero point three means thirty percent. Random state fixes the shuffle, so you get the same split every time.


## Ask the Neighbours

> TEACHER: "First model: k nearest neighbours. A new fruit arrives, and we don't know if it's ripe."

> ROBOT: "Should I ask it nicely?"

> TEACHER: "Ask its neighbours! Find the training fruits closest to it, and let them vote."

> TEACHER: "To find the closest, we measure distance. Here's the new fruit, at zero point two, zero point two. And here's a training fruit, at zero point one five, zero point two five."

> TEACHER: "First, how far apart are they across? And then, how far apart up?"

> ROBOT: "Across: minus zero point zero five. Up: plus zero point zero five."

> TEACHER: "Now square both, add them, and take the square root. That gives the straight line distance."

> ROBOT: "Zero point zero zero two five, plus zero point zero zero two five. Square root... zero point zero seven!"

That's the distance formula, from Pythagoras. Do it for all two hundred and ten training fruits, and sort them. The five closest are zero point zero seven, zero point zero nine, zero point one two, zero point one five, and zero point one seven away.

> TEACHER: "Now the vote. Four of the five are ripe. One is unripe."

> ROBOT: "Four to one. Ripe!"

K is how many neighbours get a vote. Here, k is five. This model doesn't really train at all. It just stores every point, and does all the work when you ask.

> ROBOT: "So I'm lazy, but correct."


## Grading the Model

> TEACHER: "Now let's grade it on the ninety hidden fruits. Count how many it gets right."

> ROBOT: "Eighty two right, out of ninety."

> TEACHER: "Now divide."

> ROBOT: "Eighty two divided by ninety. Zero point nine one. Ninety one percent!"

That's accuracy: correct answers divided by total answers. In code, the model is three lines. Create it with k equal to five, fit it on the training set, and score it on the test set.

> TEACHER: "Now try k equal to one. Each fruit only asks its single closest neighbour."

On the training fruits it scores one hundred percent, because every training fruit's closest neighbour is itself. On the hidden fruits, it drops to eighty eight. Look at the map. It draws a tiny island around every noisy dot.

> ROBOT: "One hundred percent is bad?"

> TEACHER: "On the training data, it's suspicious. It means you memorised the dots, instead of learning the pattern."


## Twenty Questions

> TEACHER: "Neighbours have a problem. To answer one question, they measure the distance to every stored point. With millions of points, that's slow. So here's a different idea."

> TEACHER: "Ask yes or no questions, like the game twenty questions. Is the colour score below zero point one eight?"

> ROBOT: "Yes goes one way, no goes the other!"

Each question cuts the board into two parts, and each part gets its own next question. That's a decision tree. Here, if yes, it asks whether the colour is below minus zero point zero five. If no, whether the softness is below one point four four.

> ROBOT: "But how does the tree choose its questions?"

> TEACHER: "It tries lots of cuts, and keeps the one that leaves each side the least mixed up. The mixed up score is called Gini impurity."

> TEACHER: "Let's do it by hand. A basket of ten fruits. Nine ripe, one unripe. Square each share, add them up, and subtract from one."

> ROBOT: "Nine tenths squared is zero point eight one. One tenth squared is zero point zero one. Added up, zero point eight two. One minus that, zero point one eight."

> TEACHER: "Now a basket where every fruit is ripe."

> ROBOT: "One squared is one. One minus one. Zero! Perfectly pure."

> TEACHER: "And half and half?"

> ROBOT: "A quarter plus a quarter is a half. One minus a half, zero point five. The messiest!"

Our real first cut sends ninety seven fruits one way, mostly ripe, with a Gini of zero point two six. And a hundred and thirteen the other way, mostly unripe, with a Gini of zero point three one. Before the cut, it was zero point five. Lower is better, so the cut helps.

In code, a tree with two levels of questions scores seventy nine percent on the hidden fruits. With four levels, eighty two.


## Too Many Questions

> ROBOT: "Then let's ask a hundred questions!"

> TEACHER: "Try it. Let the tree grow with no limit."

It keeps cutting until every training fruit sits in its own pure box, eleven levels deep. Training score: one hundred percent. Test score: eighty one. Worse than four levels.

> TEACHER: "That's overfitting. Imagine a tailor who measures you while you hold your breath."

> ROBOT: "Perfect fit! Now breathe out... I can't breathe!"

> TEACHER: "It fits the training data perfectly, and nothing else. The opposite, a model too simple to catch the pattern, is called underfitting. One giant, free size robe."

Watch both scores as the tree grows deeper. The training score keeps climbing. The test score climbs, peaks at four levels, then drops. That peak is the depth we want.

> ROBOT: "But I'm not allowed to peek at the test set to find it."

> TEACHER: "Clever robot! So we split off a third pile, called the validation set. Train on one pile, tune on another, and grade on the test set only once, at the very end."


## A Forest of Guessers

In 1907, Francis Galton wrote about a contest at a livestock show, where 787 people guessed an ox's weight. The middle guess was off by less than one percent. A crowd can beat most of its members. Can a crowd of trees?

> TEACHER: "A random forest grows many trees, and makes each one a little different. First, each tree gets its own random sample of the training fruits, drawn with replacement."

> ROBOT: "With replacement?"

> TEACHER: "Let's try it with six fruits, numbered one to six. Draw one, write it down, put it back, and draw again. Six times."

> ROBOT: "Six, four, five, six, four, five. Hey! Some came out twice, and one, two and three never came out at all!"

> TEACHER: "Exactly. So every tree learns from a slightly different set. And at every question, it may only choose from a random few features."

Each tree makes its own mistakes. When two hundred trees vote, many of those mistakes cancel out. The forest scores ninety percent on the hidden fruits, better than any single tree.

> ROBOT: "But wait. The five neighbours got ninety one!"

> TEACHER: "Good catch! On a small, simple dataset, a simple model can win. On bigger, messier tables, forests usually pull ahead. No model is best everywhere. You test."

In code, the forest is three lines too. N estimators is the number of trees.


## One Tree or a Forest?

So which would you trust: one deep tree that knows its training data by heart, or two hundred rough trees that vote?

Every model today needed a person to choose the features: softness and colour. In part three, we build models that find their own features. Neural networks.

> ROBOT: "Am I conscious yet?"

> TEACHER: "No. But you can calculate Gini by hand!"

> ROBOT: "I'll take it."


## Title
Neighbours, Trees and Forests by Hand (ML Part 2)

## Description
Classification from zero: train and test sets, distance with Pythagoras, k nearest neighbours and voting, accuracy, why 100% on training data is suspicious, decision trees and Gini impurity calculated by hand, overfitting and validation, bootstrap sampling and random forests. Every step is done by hand, then in scikit-learn with real results.

One deep tree that knows its training data by heart, or two hundred rough trees that vote: which would you trust?

Chapters: run "python video.py chapters" after making the voice.

## Thumbnail idea
The robot in a burst suit with buttons flying, big text "TRAIN 100% / TEST 81%".