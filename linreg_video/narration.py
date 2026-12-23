"""Narration text and target durations (seconds) for each scene.

Target durations follow the production brief and add up to 300 seconds.
If audio/durations.json exists (written by tts.py), scenes use the real
audio lengths instead, so picture and voice stay in sync.
"""

import numpy as np
from sklearn.linear_model import LinearRegression

_rs = np.random.RandomState(42)  # same stream as np.random.seed(42) in common.py
_X = _rs.randint(50, 250, 100)
_y = 50000 + (_X * 1500) + _rs.normal(0, 20000, 100)
_m = LinearRegression().fit(_X.reshape(-1, 1), _y)
COEF_TXT = "{:,.0f}".format(_m.coef_[0])
ICPT_TXT = "{:,.0f}".format(_m.intercept_)
PRED_TXT = "{:,.0f}".format(_m.predict(np.array([[150]]))[0])

NARRATION = {
    "scene1": (
        "Imagine you're planning to buy a house. You find two houses: one is "
        "100 square meters, and the other is 200 square meters. Naturally, you "
        "expect the larger house to cost more. But how can a computer learn "
        "this relationship and predict the price of a house it has never seen "
        "before? That's exactly what Linear Regression helps us do. And today, "
        "we're going to build one from scratch using Python and Scikit-Learn."
    ),
    "scene2": (
        "Linear Regression is a supervised machine learning algorithm used to "
        "predict a continuous numerical value. It works by learning the "
        "relationship between an input feature and an output. In our example, "
        "the feature is the size of a house, while the output is its price. "
        "The model tries to find a straight line that best represents the "
        "relationship between these two variables. The equation is y hat "
        "equals m x plus c. Here x is the input feature, the house size. The "
        "letter m is the slope, or coefficient. The letter c is the "
        "intercept. And y hat is the predicted house price. Change the slope, "
        "and the line tilts. Change the intercept, and the whole line slides "
        "up or down. The model learns the best values of the slope and "
        "intercept from training data."
    ),
    "scene3": (
        "Now let's create our own dataset. We'll use NumPy to generate house "
        "sizes and corresponding prices. First we fix a random seed, so "
        "everyone gets the same numbers. Then we generate 100 house "
        "sizes between 50 and 250 square meters. For simplicity, imagine that "
        "house prices generally increase as house size increases, with a "
        "little random variation. Each price is 50,000, plus 1,500 "
        "per square meter, plus random noise. That variation "
        "makes our dataset more realistic. Plotting it shows a clear upward "
        "trend. Now for a critical detail. Right "
        "now, X is a one-dimensional array containing 100 house sizes. "
        "Scikit-Learn expects the feature matrix in the "
        "shape number of samples, by number of features, and it will not "
        "accept a plain one-dimensional feature array for fit. So we reshape "
        "X into 100 rows and 1 column. Each row is one house, and each column "
        "is one feature. The target y stays a one-dimensional array, with one "
        "price per house. So X has shape 100 by 1, and y has shape 100."
    ),
    "scene4": (
        "We now have our data, but we need an algorithm to learn from it. "
        "Scikit-Learn makes this surprisingly simple. First, we import "
        "LinearRegression. Next, we create an instance of the model. Then we "
        "call fit, passing in our feature matrix and target values. This is "
        "where the learning happens. The model analyzes the relationship "
        "between house sizes and prices and calculates the best-fitting "
        "straight line. Watch the line. It begins in a poor position, far "
        "from most of the points. For every house, the vertical gap between "
        "the actual price and the predicted price is called a residual, and "
        "these purple lines show them. Training means finding the line that "
        "minimizes the sum of squared residuals, which are the vertical "
        "differences between the actual prices and the predicted prices. "
        "As "
        "the line moves toward the data, the total drops, until it reaches "
        "the smallest possible value. That is the best-fit line. Now we can "
        "look inside the trained model. The coefficient is about " + COEF_TXT
        + ", so every extra square meter adds roughly " + COEF_TXT + " dollars "
        "to the predicted price. The intercept is about " + ICPT_TXT
        + " dollars."
    ),
    "scene5": (
        "Now comes the exciting part. Our model has learned from the training "
        "data. We can use it to predict the price of a new house. Let's "
        "imagine we have a house measuring 150 square meters. To ask the "
        "model, we hand it a two-dimensional array, which is why 150 sits "
        "inside double square brackets. We pass that value into the model using "
        "predict, and the model estimates its price based on the relationship "
        "it learned. On the graph, we find 150 on the horizontal axis, travel "
        "up to the regression line, and then across to the vertical axis. The "
        "line says that a 150 square meter house should cost about "
        + PRED_TXT + " dollars. Behind the scenes, the model simply "
        "multiplies the slope by 150 and adds the intercept: " + COEF_TXT
        + " times 150, plus " + ICPT_TXT + ", gives that same number. The "
        "prediction comes back as an array, so we take its first element. "
        "Remember, predictions are estimates, not guaranteed selling prices."
    ),
    "scene6": (
        "So far, we've used just one feature: house size. But real-world "
        "house prices depend on several factors. We could also include the "
        "number of bedrooms, location, and other relevant information. In "
        "that case, our feature matrix becomes two-dimensional, with multiple "
        "columns. Here, X_multi now has shape 100 by 2. A multiple linear "
        "regression model can learn the contribution of each feature to the "
        "predicted price."
    ),
    "scene7": (
        "And that's Linear Regression! We've generated data with NumPy, "
        "visualized the relationship, trained a real machine learning model "
        "with Scikit-Learn, and used it to predict a house price. This is one "
        "of the foundations of machine learning, and understanding it will "
        "make more advanced algorithms much easier to learn. Subscribe to The "
        "Code Artist, where we turn complex programming concepts into clear "
        "visual experiences."
    ),
}

TARGET_SECONDS = {
    "scene1": 30,
    "scene2": 44,
    "scene3": 55,
    "scene4": 70,
    "scene5": 56,
    "scene6": 25,
    "scene7": 20,
}

SCENE_ORDER = ["scene1", "scene2", "scene3", "scene4", "scene5", "scene6", "scene7"]
