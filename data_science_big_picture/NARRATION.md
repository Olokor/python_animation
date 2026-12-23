# Narration script (exactly as passed to `self.voiceover`)

Voice: en-US-GuyNeural, +5% rate. Timestamps are targets; real timing comes from the synthesized audio.


## Scene1_Intro  (0:00 - 0:45)

1. Every second, the world creates an enormous amount of data.
2. Purchases, searches, social media posts, sensor readings, images, audio, and website interactions.
3. Every click. Every purchase. Every search. Every interaction.
4. But raw data alone is not knowledge. A mountain of records does not automatically give us better decisions.
5. So here is the question: how do we turn all this data into something useful?
6. This is Data Science: the big picture.

## Scene2_Hierarchy  (0:45 - 1:40)

1. Let's start with a map of the territory. The outer field is Data Science, which uses a broad range of methods to extract knowledge and value from data.
2. Inside this landscape sits Data Analytics. Analysts investigate data to answer questions and support decisions.
3. Next is Machine Learning, which learns patterns from data to make predictions or decisions.
4. Within machine learning is Deep Learning, which uses neural networks with many layers.
5. And inside deep learning are Large Language Models, specialized models for working with language.
6. Notice that analytics and machine learning overlap, because they often share the same data and tools. This is a simplified conceptual map, not a universal formal classification.
7. Our first stop is Data Analytics, so let's look at it more closely.

## Scene3_Analytics  (1:40 - 3:25)

1. Imagine an online retailer, a fictional company called ShopSphere. Every number you will see here is illustrative.
2. Customers browse products, add items to their carts, and complete orders.
3. Every completed order creates a transaction record. Soon the company has millions of them.
4. Each record is a row in a database table: an order ID, a date, a product, a price, a quantity, a region, and a discount.
5. A natural question is: what influenced sales the most in 2025?
6. Data analysts answer questions like this with a workflow. First, collect the data. Then clean it, and explore it.
7. Next, visualize the patterns, interpret the findings, and make informed decisions.
8. Real data is messy. It can contain missing values and duplicate rows.
9. Cleaning repairs these problems, so the charts we build can be trusted.
10. Now we visualize the patterns. Here are monthly sales for 2025, in millions of dollars.
11. Sales climb gently through the summer, then jump sharply in November and December.
12. The chart reveals a seasonal pattern. But it does not tell us what caused the increase.
13. Next we compare possible influences: discounts, advertising spending, holiday periods, and product availability.
14. In this illustrative example, holiday periods show the strongest association with sales.
15. But association is not causation. Two things rising together does not prove that one causes the other.
16. More analysis is needed before we can say what caused the increase.
17. Even so, the insight is useful. The sales team can use it to plan inventory and marketing campaigns.
18. Analysts rely on a handful of tools. Python is the programming language that ties everything together.
19. Pandas organizes data into tables.
20. NumPy handles fast numerical arrays.
21. Matplotlib and Seaborn create charts and statistical graphics.
22. Jupyter Notebook mixes code, charts, and notes in one place.
23. And SQL lets us query databases.

## Scene4_ML  (3:25 - 5:20)

1. Analytics explains what happened. But what if we want a computer to learn patterns and make predictions on new data?
2. That is machine learning. We give the computer training data. Each record becomes a list of numbers, called a feature vector, which flows into a model.
3. Machine learning algorithms find patterns in examples, then use those patterns to make predictions or decisions on new examples.
4. Let's see it with dogs. Suppose we want a model that can tell a Beagle from a German Shepherd.
5. We give it labeled training examples. Beagles have long, floppy ears and shorter muzzles. Shepherds have upright ears and longer snouts. The model learns which features go with which label.
6. Now an unseen dog arrives. The model compares its features to what it has learned.
7. It predicts: Beagle, with eighty-seven percent model confidence. This result is hypothetical and illustrative.
8. Training is the learning phase. Inference is using the trained model on new data. And models can make errors, especially when the training data does not represent the real world.
9. This setup is called supervised learning. We provide features and known labels, a training algorithm builds a model, and the trained model makes predictions.
10. Predicting a house price from its size and location is one example. Flagging spam email is another.
11. Now remove the labels. In unsupervised learning, the algorithm looks for structure by itself.
12. Points that are similar group together. Retailers use this for customer segmentation. The algorithm finds the groups, but humans decide what they mean.
13. Machine learning offers many models. Linear regression fits a line to predict a number.
14. Logistic regression estimates the probability of a category.
15. Decision trees ask a sequence of yes-or-no questions.
16. Random forests combine many trees and let them vote.
17. K-means groups data around centers.
18. Support vector machines draw the boundary with the widest margin between classes.
19. These models work well when we choose good features. But for images, speech, and language, we need something more powerful.

## Scene5_Deep  (5:20 - 6:50)

1. Why not just write rules? To a computer, a photo is only a grid of numbers. Describing every cat with hand-written rules would be endless, and the rules would keep breaking.
2. A simple model maps inputs straight to an output. A neural network adds layers in between.
3. An input layer receives the data. Hidden layers transform it step by step. An output layer produces the result.
4. Each node activates, and signals flow forward through the connections. With training, the network learns useful representations of the data.
5. Deep learning powers many tasks. In image recognition, early layers detect edges, later layers find shapes, and deeper layers recognize whole objects.
6. In speech recognition, a network turns an audio waveform into learned sound patterns, and then into words.
7. In language, text becomes tokens, and the network builds contextual representations of them. These are simplified teaching illustrations, not exact pictures of every network.
8. Data comes in two broad forms. Structured data fits neatly into a table with a fixed schema, like customer records.
9. Images, audio, video, and free-form text do not naturally fit a simple fixed table. They can still be stored in databases, and converted into structured numeric representations.
10. Deep learning can learn useful features from such complex inputs. But it does not always beat simpler methods. The best choice depends on the task, data quality, dataset size, computing resources, and performance needs.
11. And one kind of complex data, language, led to a major breakthrough.

## Scene6_LLM  (6:50 - 8:15)

1. Take a simple sentence: Data science helps us understand the world. A language model first breaks it into tokens, small pieces of text.
2. These tokens enter a Transformer, a deep learning architecture designed for sequences.
3. Its key idea is attention, a mechanism that helps the model represent relationships between tokens.
4. When processing the word understand, attention gives some tokens more weight than others. Thicker connections mean stronger relevance, and each token's representation is updated using its context.
5. Attention weights are a useful picture, but on their own they do not fully explain a model's reasoning.
6. To build a large language model, text documents flow into a training pipeline: text data, tokenization, Transformer training, and a trained language model that can generate text.
7. Many LLMs learn during pretraining by predicting the next token. Given the cat sat on the, the model scores possible continuations.
8. It picks a likely one, and the sentence continues. Exact training methods vary by model.
9. This simple skill supports applications such as AI assistants, summarization, translation, coding assistance, and question answering.
10. LLMs can be very useful, but they can also make mistakes or produce unsupported claims, so their outputs deserve checking.
11. So remember: LLMs are a specialized category of deep learning models, often built using Transformer architectures.
12. Not all Transformers are LLMs, and not all deep learning models are Transformers.

## Scene7_BigPicture  (8:15 - 9:00)

1. Let's bring it all together.
2. Data Science extracts knowledge and value from data.
3. Data Analytics reveals patterns and answers questions.
4. Machine Learning learns from those patterns to make predictions.
5. Deep Learning models complex relationships with many-layered networks.
6. And Large Language Models bring powerful language capabilities.
7. The sales chart, the dog classifier, the neural network, and the language tokens all belong to one connected ecosystem.
8. Analytics reveals patterns.
9. Data is the raw material.
10. Deep learning models complex relationships.
11. Machine learning learns from them.
12. LLMs bring powerful language capabilities into the picture.
13. This is the big picture of Data Science.
