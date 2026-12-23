EVERY LINEAR REGRESSION MODEL EXPLAINED - SIMPLE TO ELASTIC NET  |  The Code Artist  |  16:9, about 28 min

1. Once: install the three fonts in fonts/ ("Install for all users"), have ffmpeg on PATH, then
      python -m pip install -r requirements.txt
2. python video.py stills     optional: a picture of every line in ./stills
3. python video.py all        voices -> film -> sound -> .mp4 + .srt + thumbnail
   Stopped or crashed? Run the same command again. Finished parts and voices are kept.
4. python video.py chapters   exact chapter times, after the voices exist

CHANGE THINGS
   script.py   every spoken word          boards.py   what is written on the board
   sets.py     cafe, park, prairie, 3D    data.py     every number (all computed)
   Changed one spoken line? Delete audio/<line id>.mp3 and run "all" again.

GOOD TO KNOW
   All data is small or made up for teaching, and the film says so for the ten clues.
   Lasso by hand, (3 - lambda) / 2, charges HALF the squared mistakes plus lambda x |w|. The board says this in small print.
   scikit-learn also divides by the number of rows, so its alpha is not the same number as this lambda (here alpha = lambda / 3).
   The "more clues" curve (about 9 min in) is a sketch of the idea, and is marked as one.
   Homework answer (Ridge, lambda = 2): 3 / (2 + 2) = 0.75

POSTING
* youtube
   * title: Every Linear Regression Model Explained (Simple to Elastic Net)
   * description:
     A curve scored 10 out of 10 on its practice data. Then it predicted a focus score of minus ten. This lesson shows you why, and how to stop it.

     We build the whole regression family by hand, with numbers small enough for paper, then in Python: simple, multiple and polynomial regression, then Ridge, Lasso and Elastic Net. You will see why Lasso reaches exactly zero and Ridge never does, what correlated features do to your weights, and how to choose lambda with cross validation.

     Your turn: take the three flats and work out Ridge with lambda = 2. Post your answer. And if you could keep only one, is it the leash (Ridge) or the rope (Lasso)?

     CHAPTERS: paste the output of "python video.py chapters" here, with 0:00 Intro on the first line
   * hashtags: #MachineLearning #LinearRegression #Python #DataScience #TheCodeArtist
   * pinned comment: Ridge with lambda = 2. What is w? And which one do you keep: A) the leash or B) the rope?
* facebook
   * description: A robot got a perfect score and then said your focus after four coffees is minus ten. Here is the whole regression family, by hand and in Python, for beginners.
   * hashtags: #MachineLearning #Python #LearnToCode
* linkedin
   * description:
     Ridge divides. Lasso subtracts. That one difference is why Lasso can drop a feature and Ridge never will.
     I made a 28 minute lesson that works out simple, multiple, polynomial, Ridge, Lasso and Elastic Net regression by hand, on three data points, before touching scikit-learn.
     Which one do you reach for first on a new table, and why?
   * hashtags: #MachineLearning #DataScience #Statistics #Python
* x (twitter)
   * description: Simple, Ridge, Lasso and Elastic Net are one fraction: 3 / 2. Change the bottom, the top, or both. Full lesson by hand.
   * hashtags: #MachineLearning #Python
