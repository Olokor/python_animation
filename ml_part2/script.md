# Machine Learning, Part 2: Neighbours, Trees and Forests

Channel: The Code Artist. Preview length about 7.7 minutes (final length depends on the Edge TTS audio).

Voices: NARRATOR = en-US-GuyNeural, MODEL (robot) = en-GB-RyanNeural, TEACHER = en-NG-EzinneNeural

All scores are real scikit-learn results on make_moons(n_samples=300, noise=0.32, random_state=1), 70/30 split.


## Eight Hundred Guesses

In 1907, the statistician Francis Galton wrote about a contest at a livestock show in Plymouth, England.

For sixpence, anyone could guess what one ox would weigh after the butcher was done. Farmers. Butchers. People who knew nothing about cattle.

Galton kept 787 readable tickets. He lined the guesses up from lowest to highest, and took the one in the middle.

He reported the middle guess as 1,207 pounds. The real weight was 1,198. Off by less than one percent.

> MODEL: "Wait. The crowd beat the butchers?"

> TEACHER: "The middle of the crowd did."

> MODEL: "So many ordinary guesses can make one good answer?"

> TEACHER: "Keep that question. We will need it."

That question sits under some of the strongest tools in machine learning. But first we need one good guesser, and a fair way to grade it.


## Two Kinds of Fruit

In part one, our model drew a straight line to predict a number, the rent. Predicting a number is called regression.

Today the answer is a category. Ripe or unripe. Spam or not spam. That is called classification.

> MODEL: "What are all these dots?"

> TEACHER: "Three hundred fruits. Softness goes across, colour goes up. Orange means ripe. Blue means unripe."

> MODEL: "Are they real fruits?"

> TEACHER: "No. Made up, so we can see everything."

This toy dataset is called two moons. The groups curl around each other, so no straight line can split them cleanly.

Before any model sees it, we hide thirty percent of the points. That is the test set. The model learns from the rest, the training set. We only grade it on points it has never seen.

> MODEL: "Why hide them?"

> TEACHER: "If you grade on what it studied, you only measure memory."


## Ask the Neighbours

In February 1951, two Berkeley statisticians, Evelyn Fix and Joseph Hodges, wrote a report for the US Air Force School of Aviation Medicine. Inside was one of the simplest ideas in this whole series.

A new fruit arrives. Find the training points closest to it. Let them vote.

That is k nearest neighbours. K is how many neighbours get a vote. Here k is five. Four orange, one blue. Ripe.

> MODEL: "When does it train?"

> TEACHER: "It doesn't. It stores every point, and does the work when you ask."

Here it is in Python, with the scikit-learn library. Build it, fit it, score it on the hidden points.

Ninety one percent of the hidden fruits, correct.

Now set k to one. Each new point asks only its single closest neighbour. Training score, one hundred percent. Test score falls to eighty eight. Look at the map. It wraps a little island around every noisy dot.

> MODEL: "One hundred percent is bad?"

> TEACHER: "On the training data, it is suspicious."


## Twenty Questions

Neighbours have a cost. To answer one question, they measure the distance to every stored point. With millions of points, that gets slow.

So try another approach. Ask yes or no questions. Is the colour score below 0.18? If yes, is it below minus 0.05? If no, is the softness below 1.44?

Every question cuts the board in two. That is a decision tree. In 1984, Leo Breiman, Jerome Friedman, Richard Olshen and Charles Stone published the method behind most of today's tree libraries. They called it CART.

> MODEL: "How does it choose the question?"

> TEACHER: "It tries many cuts and keeps the one that leaves each side the least mixed."

One common score for mixed is Gini impurity. One minus the sum of each share squared. All one kind gives zero. Half and half gives zero point five.

> MODEL: "Like laundry. Whites here, colours there."

> TEACHER: "And one red sock in the whites is impurity."

Two levels of questions score seventy nine percent on the test set. Four levels, eighty two. So what if we never stop asking?


## The Tailor's Trap

Let the tree grow with no limit. It keeps cutting until every training point sits in its own pure box, eleven levels deep. Training score, one hundred percent. Test score, eighty one. Worse than four levels.

Picture a tailor who measures a customer while he holds his breath. The suit fits perfectly. Then he breathes out.

> MODEL: "I cannot breathe in this suit!"

> TEACHER: "You fit the training data too well."

That is overfitting. The model learned the noise in its training points, not the pattern. The opposite, a model too simple to catch the pattern, is underfitting. One huge free size kaftan.

Watch both scores as the tree gets deeper. Training keeps climbing. The test score rises, peaks at four levels, then sags.

To pick that depth without peeking at the test set, carve out a third pile, the validation set. Train on one pile. Tune on another. Grade once, at the very end.

> MODEL: "Three piles of the same fruit?"

> TEACHER: "Three piles. One honest grade."


## A Forest of Guessers

Back to the ox. Can many rough guessers beat one?

In 2001, Leo Breiman published random forests. Grow hundreds of trees. Give each tree a random sample of the training points, and a random choice of features at every cut. Then let them vote.

Each tree overfits in its own direction. When they vote, many of those mistakes cancel out, like the high and low guesses at the ox show.

Two hundred trees, same data. The test score climbs from eighty one to ninety percent.

> MODEL: "So the crowd wins again."

> TEACHER: "Look closer. The five neighbours scored ninety one."

> MODEL: "The tiny model beat the forest?"

On this small toy set, yes. On bigger, messier tables, forests usually pull ahead. No model wins everywhere. You test.

Crowds of models have won real money. In 2006, Netflix offered one million dollars to anyone who could beat its movie recommender by ten percent. In 2009, a team called BellKor's Pragmatic Chaos won it by blending many models together.

Then Netflix never put the final winning blend into service. It said the extra accuracy did not justify the engineering effort.

> MODEL: "A million dollars, and they did not use it?"

> TEACHER: "Accuracy is not the only cost."


## One Genius or a Crowd?

So which would you trust? One deep model that knows its training data by heart? Or a crowd of rough guessers that disagree?

Every model today shared one weakness. We handed it the features. Softness. Colour. A person picked them.

In part three, we build models that find their own features. Neural networks.


## Title
787 Guesses Beat the Experts. Can Machines Do It Too? (ML Part 2)

## Description
In 1907, Francis Galton found that the middle of 787 guesses at a livestock show landed within one percent of an ox's real weight. Part 2 follows that idea into machine learning: k nearest neighbours, decision trees, overfitting, and random forests, with real scikit-learn code and real results on screen.

One deep model that knows its training data by heart, or a crowd of rough guessers? Which would you trust, and why?

Chapters: run "python video.py chapters" after making the voice to get exact timestamps.

Facts checked December 2026. Sources: Galton, "Vox Populi", Nature 75 (7 March 1907) and Wallis, Statistical Science (2014); Fix and Hodges, "Discriminatory Analysis", USAF School of Aviation Medicine (February 1951); Breiman, Friedman, Olshen and Stone, Classification and Regression Trees (1984); Breiman, "Random Forests", Machine Learning 45 (2001); Fortune and Caltech reporting on the Netflix Prize (2006-2009); Netflix Tech Blog via BGR (2012) on not deploying the final blend.

## Thumbnail idea
The robot in a suit with its buttons flying off, a big yellow tag "TRAIN 100% / TEST 81%".