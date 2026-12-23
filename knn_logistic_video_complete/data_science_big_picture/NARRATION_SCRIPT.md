# Narration script — Data Science: The Big Picture

The actual narration is embedded in `data_science_big_picture.py` inside `self.voiceover(text=...)` blocks so the generated audio is synchronized during rendering. Approximate chapter targets follow the requested structure; final timestamps must be measured from the rendered MP4 because Edge TTS durations vary.

## 1. The world generates data
Every click leaves a trace. Every purchase creates a record. Every search, image, sensor reading, and conversation adds to the growing stream of digital data.
Imagine those individual traces multiplying into millions of records. The challenge is not simply collecting data. It is discovering what the data can tell us.
This is the big picture of data science: moving from raw information toward useful understanding, predictions, and better decisions.

## 2. The conceptual map
Data science is the broad practice of extracting knowledge and value from data. It can combine statistics, programming, domain expertise, visualization, and machine learning.
Data analytics focuses on investigating data to answer questions and support decisions. Analytics and machine learning can overlap, and analytics is not limited to one formal box.
Machine learning learns patterns from examples to make predictions or decisions. Deep learning is a family of machine learning methods based on neural networks with multiple layers.
Large language models, or LLMs, are specialized deep learning models for language tasks. This is a simplified conceptual map, not a universal formal classification.

## 3. Analytics and e-commerce
Picture a fictional online-shopping company. Customers browse products, add items to carts, and place orders. Each interaction becomes a record the company can analyze.
In our illustrative scenario, the database grows to ten million sales records. The number is hypothetical. It is not a claim about Amazon or any real company's private data.
Real records may contain missing values, duplicated orders, inconsistent dates, or impossible quantities. Cleaning identifies these problems before they distort the analysis.
After collection and cleaning, analysts explore the records, visualize patterns, interpret the evidence, and help teams make informed decisions.
Here are illustrative monthly sales figures for 2025, measured in millions of dollars. Watch the bars grow: sales rise overall, with a pronounced increase in November and December.
A seasonal pattern is visible, but a chart alone cannot tell us why sales increased. Discounts, advertising, holidays, and product availability may all be related to sales.
In this example, holiday periods coincide with higher sales. More analysis is needed to separate seasonality from the effects of discounts and advertising. The team can use the finding to plan inventory and marketing tests.
Python is the programming language. Pandas organizes tabular data. NumPy provides numerical arrays. Matplotlib and Seaborn create charts. Jupyter supports interactive notebooks, and SQL queries relational databases.

## 4. Machine learning
Analytics helps us understand what happened. Machine learning asks a different question: can a computer learn patterns from examples and use them on new data?
For a dog classifier, training examples show the model labelled Beagles and German Shepherds. The model adjusts its internal parameters to reduce mistakes on those examples.
Now an unseen dog arrives. Our illustrative model predicts Beagle with eighty-seven percent confidence. This is a teaching example, not a validated prediction. Real performance depends on representative data and careful evaluation.
In supervised learning, examples have known labels. House-price prediction estimates a number, while spam classification predicts a category. The trained model then applies learned patterns to new inputs.
Unsupervised learning starts without target labels. A clustering algorithm can group customers with similar buying behavior. People still need to interpret what those groups mean and whether they are useful.
Linear regression fits a line to estimate a continuous value. Logistic regression estimates class probabilities. Decision trees split data through rules, and random forests combine many trees.
K-means groups points around cluster centers. Support vector machines seek a boundary that separates classes with a useful margin. No single algorithm is best for every problem.

## 5. Deep learning
Images, speech, and language can contain complex patterns. Deep learning uses neural networks with multiple layers to learn useful representations from data, rather than relying only on hand-written rules.
A simplified network has an input layer, hidden layers, and an output layer. Signals move through connections, and nodes activate according to learned parameters. Actual architectures vary, but the layered idea is central.
For images, learned features may progress from edges to shapes and larger visual patterns. Speech models learn from audio signals, while language models learn representations that capture aspects of context.
Structured data fits a defined schema, like customer ID, age, purchases, and revenue. Images, audio, video, and free-form text are more complex to represent in a simple fixed table, though they can still be stored in databases.
Deep learning is powerful, but it does not always beat simpler methods. The right choice depends on the task, data quality and quantity, compute, and performance requirements.

## 6. Transformers and LLMs
Consider this sentence: Data science helps us understand the world. A language model processes text as tokens, which are pieces of text such as words, parts of words, or punctuation.
A Transformer uses attention mechanisms to help represent relationships between tokens. Highlight one token, then connect it to others with different strengths. These lines illustrate attention, not a complete explanation of model reasoning.
Many large language models learn during pretraining by predicting the next token from context. Training methods differ, and later stages may further shape how a model responds.
For example: the cat sat on the blank. A model scores possible continuations and generates a token such as mat. The output can be useful, but language models can also produce errors or unsupported claims.
LLMs support assistants, summarization, translation, coding help, and question answering. LLMs are a specialized category of deep learning models, often built with Transformers. Not all Transformers are LLMs, and not all deep learning models are Transformers.

## 7. Bringing the big picture together
Bring the pieces together. Data science is the broad landscape. Analytics helps us understand data, machine learning learns patterns, deep learning models complex relationships, and large language models bring powerful language capabilities into the picture.
Remember the sales chart, the dog classifier, the neural network, and the text tokens. They are different examples of how data can be organized, analyzed, and used to build systems that learn.
Data is the raw material. Analytics reveals patterns. Machine learning learns from them. Deep learning models complex relationships. LLMs bring powerful language capabilities into the picture.
This is the big picture of data science.
