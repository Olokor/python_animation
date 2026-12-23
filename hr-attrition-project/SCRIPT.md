# My AI Scored 84% And Caught Nobody

Code along with DEV_O and the robot. **DEV_O** lines are yours to record. The robot is a computer voice.

## How to record

1. One recording per chapter. Say the chapter number first, then leave two seconds of silence.
2. Read only the **DEV_O** lines. Leave about one second between lines.
3. Made a mistake? Stay quiet for two seconds and say the whole line again. The last take is used.
4. Same room, same microphone, same distance for every chapter. Turn off the fan.
5. Small changes of words are fine. Do not change a number.
6. Save as wav or m4a: chapter01, chapter02 and so on.

---

## Chapter 1: My AI Is 84% Right And Useless

*Scene:* an office. The robot wears a tie and a badge: HR. Desks behind him are slowly getting empty.

**Robot** `a1` I got a job! I work in H R now. I built an A.I. that knows who is going to quit. And it's right eighty four percent of the time!

**DEV_O** `a2` Eighty four percent, on your first day? Show me.

**Robot** `a3` Ask it about anybody!

**DEV_O** `a4` Okay. The guy who's packing his desk?

**Robot** `a5` He stays!

**DEV_O** `a6` How about the woman holding a goodbye cake?

**Robot** `a7` She stays!

**DEV_O** `a8` Robot, does it ever say somebody leaves?

**Robot** `a9` No. Why would it? It's right eighty four percent of the time!

**DEV_O** `a10` Today we fix this. You and I are going to build a real machine learning project, from an empty notebook to a finished model. You type every line with me.

**DEV_O** `a11` You'll learn why a high score can lie to you, how to balance your data, how to read a confusion matrix and a ROC curve, and how to find out which clue really matters.

**DEV_O** `a12` You don't need to know any machine learning. If you can add and multiply, you're ready.

**Robot** `a13` And if you can't, sit next to me.

---

## Chapter 2: Open The File

*Scene:* the notebook fills the screen. The robot sits in the corner at his own small laptop.

**DEV_O** `b1` Open the empty notebook. The link is in the description. It runs in your browser with Google Colab, so you don't need to install anything. Also, I have added a little code snippet you can copy, in the description, that loads the HR dataset that we are going to be working with. So you just copy that, paste it inside your notebook, and run it.

**DEV_O** `b2` Here's how it works. We're going to be doing all of the coding for this project right in this video. You can pause the video to follow up with your code. Ensure you're typing all of the code, because your fingers learn faster than your eyes.

*We type:*

```python
import pandas as pd

workers = pd.read_csv("hr.csv")
workers.head()
```

*It prints:*

```
 Age Attrition BusinessTravel DailyRate ... YearsWithCurrManager
0 41 Yes Travel_Rarely 1102 ... 5
1 49 No Travel_Frequently 279 ... 7
2 37 Yes Travel_Rarely 1373 ... 0
3 33 No Travel_Frequently 1392 ... 0
4 27 No Travel_Rarely 591 ... 2
```

**DEV_O** `b3` Okay, first we import pandas. Pandas is a tool in Python that helps us work with tables. Then we read the file, and we call the table workers. And head shows us the first five rows.

**Robot** `b4` One row is one worker!

**DEV_O** `b5` Yes. One column is one fact about that worker. The age. The job. How far they live from work.

*We type:*

```python
workers.shape
```

*It prints:*

```
(1470, 35)
```

**DEV_O** `b6` How big is the table? Type workers dot shape. One thousand, four hundred and seventy workers, and thirty five columns.

**Robot** `b8` It says here that I B M made this data up, so that people can practise. Nobody in here is real. Good! I was starting to worry about the guy with the desk.

*We type:*

```python
workers["Attrition"].value_counts()
```

*It prints:*

```
Attrition
No     1233
Yes     237
Name: count, dtype: int64
```

**DEV_O** `b9` Now the column we care about. Attrition. It's a fancy word for, this person left the company. Value counts will count each answer for us.

**DEV_O** `b10` From the data, we can see that one thousand, two hundred and thirty three people stayed, and two hundred and thirty seven left.

**Robot** `b11` So most people stay. That's why I always say, he stays!

**DEV_O** `b12` And that's exactly your problem. Remember these two numbers. One big group, one small group. We call that an imbalanced dataset.

---

## Chapter 3: Clean The Table

**DEV_O** `c1` Okay. Before we learn anything, we clean the data. We ask some questions. Is something missing? Is something useless? And is something written in a way that the machine can't read?

*We type:*

```python
workers.isna().sum().sum()
```

*It prints:*

```
0
```

**DEV_O** `c2` Question one. Isna means, is it empty? Then we add up all the empty boxes. The first sum counts every column, and the second one adds the columns together.

**Robot** `c3` Zero! Nothing is missing!

**DEV_O** `c4` Well, enjoy it. In real life, that almost never happens. You are always going to find something missing inside of your data. Always.

*We type:*

```python
same = workers.columns[workers.nunique() == 1]
print(list(same))
```

*It prints:*

```
['EmployeeCount', 'Over18', 'StandardHours']
```

**DEV_O** `c5` Question two. Is there a column where everybody has the same answer? Nunique counts the different answers in a column. If it's one, everybody is the same.

**Robot** `c6` Employee count, over eighteen, and standard hours.

**DEV_O** `c7` If every worker has the same answer, can it help you to tell them apart?

**Robot** `c8` It's like describing a thief and saying, he had a head.

*We type:*

```python
workers = workers.drop(columns=same)
workers = workers.drop(columns="EmployeeNumber")
workers["left"] = (workers["Attrition"] == "Yes").astype(int)
workers = workers.drop(columns="Attrition")
workers.shape
```

*It prints:*

```
(1470, 31)
```

**DEV_O** `c9` Perfect. So those three go out. And the employee number goes out too. It's only a name tag.

**DEV_O** `c10` Then we make a new column, called left. It's one if the person left, and zero if they stayed. Machines like numbers more than yes and no. And now we don't need the old column.

**DEV_O** `c11` You can go ahead and check the shape again. It should have thirty one columns, which gives us thirty clues and one answer. So this is our features and target vector.

---

## Chapter 4: Look Before You Learn

**DEV_O** `d1` Now be a detective. Before you ask a machine, look for yourself. My first suspect is overtime. So you're looking for clues that will really make employees leave the company.

*We type:*

```python
workers.groupby("OverTime")["left"].mean().round(2)
```

*It prints:*

```
OverTime
No     0.10
Yes    0.31
Name: left, dtype: float64
```

**DEV_O** `d2` Group by overtime. That makes two piles, the people with overtime, and the people without. And in each pile, we take the average of left.

**Robot** `d3` The average of zeros and ones? What does that even mean?

*On the board:* ten little workers, 0 0 0 0 0 0 0 1 1 1, sum 3, 3 / 10 = 30%

**DEV_O** `d4` Good question. Take ten workers. Three left, so three ones. And the rest are zeros. Add them up.

**Robot** `d5` Three!

**DEV_O** `d6` Then divide by ten workers.

**Robot** `d7` Zero point three. Oh! It's thirty percent! The average is the part that left!

**DEV_O** `d8` Yeah, that's the trick. Now read the results.

**Robot** `d9` Without overtime, ten percent left. With overtime, thirty one percent!

**DEV_O** `d10` Three times as many. That's a strong clue. Now let's try another one. How happy are they with the job? One is low, four is very high. This time, we ask for a chart.

*We type:*

```python
workers.groupby("JobSatisfaction")["left"].mean().plot.bar()
```

*It draws:*

![bars](nb_img/bars.png)

**Robot** `d11` The unhappy people leave more!

**DEV_O** `d12` Yes. Twenty three percent of the least happy people left. And eleven percent of the happiest people. Be careful, though. This shows that two things go together. It doesn't prove that one causes the other.

---

## Chapter 5: Words Become Switches

**Robot** `e1` Okay, enough looking. I'm ready to train! I'll give it the whole table. And run!

*We type:*

```python
from sklearn.linear_model import LogisticRegression

LogisticRegression().fit(workers.drop(columns="left"),
                         workers["left"])
```

*It prints:*

```
ValueError: could not convert string to float: 'Travel_Rarely'
```

**Robot** `e2` Aaah! Red! It's angry with me!

**DEV_O** `e3` Everybody gets red errors, every single day. You don't need to read all of it. Just go to the last line.

**Robot** `e4` Could not convert string to float. Travel rarely.

**DEV_O** `e5` A string is a piece of text. A float is a number. So the machine is telling you, hey, I found the words travel rarely, and I can't do math with words.

**Robot** `e6` That was our question three! Something that the machine can't read!

*On the board:* one column BusinessTravel becomes switches. rarely 0 1, frequently 1 0, never 0 0

**DEV_O** `e7` So we turn words into switches. This particular worker travels a lot. So the switch called frequently is one, and the switch called rarely is zero.

**Robot** `e8` And somebody who never travels?

**DEV_O** `e9` Both switches are off. Zero, zero. So we don't need a third switch. That's why we say, drop first.

*We type:*

```python
clues = pd.get_dummies(workers.drop(columns="left"),
                       dtype=int, drop_first=True)
left = workers["left"]
clues.shape
```

*It prints:*

```
(1470, 44)
```

**DEV_O** `e10` Get dummies builds all the switches for us. We take out the answer, left, and we keep it on its own. Now we have forty four columns, and every one of them is a number.

---

## Chapter 6: Hide The Final Exam

**DEV_O** `f1` If a teacher gives you the exam questions a day early, and you get everything right, are you clever?

**Robot** `f2` I'm lucky.

**DEV_O** `f3` Exactly. So we take one worker out of five, and we hide them inside an envelope. The model never sees them, until the very end.

*We type:*

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    clues, left, test_size=0.2,
    stratify=left, random_state=42)
print(len(X_train), "to learn,", len(X_test), "in the envelope")
print(y_train.sum(), "leavers,", y_test.sum(), "leavers")
```

*It prints:*

```
1176 to learn, 294 in the envelope
190 leavers, 47 leavers
```

**DEV_O** `f4` Train test split does that. Test size, zero point two, is one out of five. And random state is the number of the shuffle. Use forty two, and you get the same workers as our example here.

**DEV_O** `f5` And this word is very important. Stratify. We have few leavers. With bad luck, almost all of them could land on one side. Stratify keeps the mix the same on both sides.

**Robot** `f6` One thousand, one hundred and seventy six to learn from. And two hundred and ninety four in the envelope. With forty seven leavers inside.

**DEV_O** `f7` Yeah. Close it. Hands off.

*On the board:* five piles, the test pile moves from 1 to 5

**DEV_O** `f8` But we need to practice. So we cut the learning workers into five piles. We learn from four, and we test on the last one. Then we swap, until every pile was the test once.

**Robot** `f9` So everybody gets a practice score, from a model that never saw them!

**DEV_O** `f10` Yep. That's cross validation, and you just explained it better than most textbooks.

*We type:*

```python
from sklearn.model_selection import (StratifiedKFold,
                                     cross_val_predict)
piles = StratifiedKFold(5, shuffle=True, random_state=0)

def practice(model):
    p = cross_val_predict(model, X_train, y_train,
                cv=piles, method="predict_proba")
    return p[:, 1]
```

**DEV_O** `f11` We write it once, as a function called practice. Give it a model, and it gives back a risk for every worker. Zero means, very calm. One means, almost out of the door.

---

## Chapter 7: The Lazy Robot

*Scene:* the office again. The robot has a big stamp: STAYS.

**DEV_O** `g1` Now let's test your first A.I. The one that says, everybody stays. It has a name in the code. Dummy classifier.

**Robot** `g2` Dummy?!

**DEV_O** `g3` It's the real name, I promise.

*We type:*

```python
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score

lazy = practice(DummyClassifier()) >= 0.5
print("accuracy", round(accuracy_score(y_train, lazy), 2))
print("leavers caught", (lazy & (y_train == 1)).sum())
```

*It prints:*

```
accuracy 0.84
leavers caught 0
```

**DEV_O** `g4` Two numbers. How often is it right? And how many leavers did it catch?

**Robot** `g5` Accuracy, zero point eight four. I told you! And leavers caught... zero.

*On the board:* a smoke alarm that never rings. Quiet nights: right. Fire: silent

**DEV_O** `g6` Imagine a smoke alarm that never rings. Most nights there's no fire. So most nights, it's actually right.

**Robot** `g7` And on the one night with a fire...

**DEV_O** `g8` It says nothing. This is the biggest trap in the whole project. When one group is small, you can ignore it, and still get a beautiful score.

**DEV_O** `g9` So from now on, eighty four percent is not good. It's just what you get for doing nothing.

---

## Chapter 8: The First Real Model

**DEV_O** `h1` Now, a model that really looks at the clues. It's called logistic regression, and it works with points.

*On the board:* start -2, overtime +2, loves the job -2. A ruler from 0% to 100%, S shape

**DEV_O** `h2` These are small numbers that I made up. Everybody starts with minus two points. Overtime adds two. And loving your job takes away two.

**Robot** `h3` So with overtime, I have minus two, plus two. Zero points!

**DEV_O** `h4` Zero points means fifty fifty. Nobody knows. Now add another problem. A boss who shouts, for two more points.

**Robot** `h5` Plus two! That's about eighty eight percent!

**DEV_O** `h6` And without any problems, minus two is about twelve percent. More points, more risk. But it never goes below zero percent, or above one hundred.

**DEV_O** `h7` The machine's only job is to find the right points for every clue. It guesses, it checks how wrong it was, and it changes the points a little. Again and again.

*We type:*

```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

plain = make_pipeline(StandardScaler(),
                      LogisticRegression())
risk = practice(plain)
print("accuracy", round(accuracy_score(y_train, risk >= 0.5), 2))
```

*It prints:*

```
accuracy 0.88
```

**DEV_O** `h8` Now, the code. Make pipeline puts two steps in a row. The first step is the standard scaler.

**Robot** `h9` What does it scale?

**DEV_O** `h10` Income goes into the thousands. Job satisfaction goes from one to four. The scaler puts them all on the same kind of ruler, so a big number doesn't look important just because it is big.

**DEV_O** `h11` The second step is the model. Then we send it to the practice exam. And if the risk is zero point five or more, we say, this person leaves.

**Robot** `h12` Accuracy, zero point eight eight! We beat the lazy one!

**DEV_O** `h13` By four points. But you know my next question.

**Robot** `h14` How many did it catch?

---

## Chapter 9: The Confusion Matrix

**DEV_O** `i1` To answer that, we need a better report card. Let's make one by hand first. It's a small company, with twenty workers.

*On the board:* a 2 x 2 table, filled in box by box: 13, 3, 1, 3

**DEV_O** `i2` Four of them will leave. Our alarm rings for six people. And three of those six really leave.

**Robot** `i3` So three are caught! And three alarms were wrong.

**DEV_O** `i4` Those are false alarms. Now, how many leavers did we miss?

**Robot** `i5` Four left, and we caught three. We missed one!

**DEV_O** `i6` And the other thirteen stayed, and the alarm was quiet. Four boxes. Caught, missed, false alarm, and quiet and right. That's the whole confusion matrix.

**Robot** `i7` That's not confusing at all!

**DEV_O** `i8` Now three questions. First, accuracy. How often was it right?

**Robot** `i9` Thirteen quiet ones, plus three caught. Sixteen out of twenty. Eighty percent!

**DEV_O** `i10` And the lazy robot, who never rings? He is right about the sixteen who stay. That's eighty percent too.

**Robot** `i11` The same score! But he caught nobody!

**DEV_O** `i12` That's why accuracy isn't enough. Second question. Out of the four who left, how many did we catch?

**Robot** `i13` Three out of four. Seventy five percent!

**DEV_O** `i14` That's called recall. And the third question. When the alarm rings, how often is it true?

**Robot** `i15` Six rings, three true. Fifty percent!

**DEV_O** `i16` That's called precision. So, recall asks, did you find them all? Precision asks, can I trust your alarm?

*We type:*

```python
from sklearn.metrics import ConfusionMatrixDisplay

ConfusionMatrixDisplay.from_predictions(
    y_train, risk >= 0.5,
    display_labels=["stayed", "left"])
```

*It draws:*

![matrix](nb_img/matrix.png)

**DEV_O** `i17` Now the real one. From predictions takes the true answers and our guesses, and it draws the four boxes.

**Robot** `i18` We caught eighty two. And we missed one hundred and eight!

**DEV_O** `i19` So our eighty eight percent model misses more than half of the people who leave.

*We type:*

```python
from sklearn.metrics import precision_score, recall_score

def report(risk, line=0.5):
    alarm = risk >= line
    print("accuracy ", round(accuracy_score(y_train, alarm), 2))
    print("precision", round(precision_score(y_train, alarm), 2))
    print("recall   ", round(recall_score(y_train, alarm), 2))

report(risk)
```

*It prints:*

```
accuracy  0.88
precision 0.71
recall    0.43
```

**DEV_O** `i20` Let's put all three in one small function, called report. We will need it again. The accuracy, zero point eight eight. The precision, zero point seven one. And the recall, only zero point four three.

**Robot** `i21` When it rings, it's usually right. But it's shy.

**DEV_O** `i22` Yeah, it's shy. Let's give it some confidence.

---

## Chapter 10: Class Balancing

*Scene:* a classroom. Eight loud kids shout STAY. Two quiet kids whisper leave.

**DEV_O** `j1` Why is it shy? Imagine a vote. Eight kids shout, stay. Two kids whisper, leave. Who does the teacher hear?

**Robot** `j2` The eight. I can't hear the other two at all.

**DEV_O** `j3` The machine has the same problem. It wants a small total mistake. And the easiest way is to please the big group.

*On the board:* three ways: throw some away, make copies, turn up the volume

**DEV_O** `j4` There are three ways to fix it. One. Send some of the loud kids home, until the groups are equal. That's called undersampling. But you throw away good data. That's the trade-off.

**DEV_O** `j5` Two. Copy the quiet kids. That's called oversampling. It works, but there's a trap inside. I'll show you in a minute.

**DEV_O** `j6` And three. Give the quiet kids a microphone. Yeah, you definitely hear them.

**Robot** `j7` I like the microphone.

**DEV_O** `j8` Me too. It's called class weights. Let's do it by hand. Eight stay, two leave. How loud must each leaver be, so that both groups are equally loud?

**Robot** `j9` Eight divided by two. Four! Every leaver counts four times!

**DEV_O** `j10` So before, missing both leavers cost two points. And now?

**Robot** `j11` Two times four. Eight points! Ouch! Now I can't ignore them any more!

**DEV_O** `j12` In our real data, we have nine hundred and eighty six who stayed, and one hundred and ninety who left. So every leaver counts about five times.

*We type:*

```python
fair = make_pipeline(StandardScaler(),
          LogisticRegression(class_weight="balanced"))
fair_risk = practice(fair)
report(fair_risk)
```

*It prints:*

```
accuracy  0.74
precision 0.36
recall    0.74
```

**DEV_O** `j13` And in code, it's one small change. Class weight, equals, balanced. That's all. Now run the same report.

**Robot** `j14` Recall went up! From zero point four three, to zero point seven four!

**DEV_O** `j15` And the accuracy?

**Robot** `j16` It fell. Zero point seven four. That's worse than the lazy robot! Did we break it?

*We type:*

```python
ConfusionMatrixDisplay.from_predictions(
    y_train, fair_risk >= 0.5,
    display_labels=["stayed", "left"])
```

*It draws:*

![matrix2](nb_img/matrix2.png)

**DEV_O** `j17` Look at the boxes. Before, we caught eighty two leavers. And now?

**Robot** `j18` One hundred and forty one! But there are also two hundred and fifty one false alarms.

**DEV_O** `j19` That's the price. The alarm rings more, so it finds more, but it's also wrong more often. Is that worth it?

**DEV_O** `j20` Think about what happens when it rings. Nobody gets fired. Somebody just asks, hey, how are you doing? Is there something we can make better?

**Robot** `j21` So a false alarm is only a nice chat.

**DEV_O** `j22` Well, and a missed leaver is an empty desk. Yeah, I'd rather have a few chats too many. But if every alarm was expensive, I'd choose differently.

---

## Chapter 11: The 97% Trap

*Scene:* the robot at night, with a photocopier. Copies of the same worker everywhere.

**Robot** `k1` I couldn't sleep, so I tried the copies! I copied the quiet kids until the groups were equal. And look! Ninety seven percent! I caught two hundred and forty five leavers, out of two hundred and forty seven!

**DEV_O** `k2` Hmm. When a score looks too good, don't celebrate. Get suspicious. Show me your code.

*We type:*

```python
from sklearn.ensemble import RandomForestClassifier

def copy_leavers(X, y):
    extra = X[y == 1].sample((y == 0).sum() - (y == 1).sum(),
                             replace=True, random_state=0)
    return pd.concat([X, extra]), pd.concat([y, y[extra.index]])

X2, y2 = copy_leavers(clues, left)      # WRONG: copies first
a, b, c, d = train_test_split(X2, y2, test_size=0.2,
                              stratify=y2, random_state=42)
forest = RandomForestClassifier(300, random_state=0)
guess = forest.fit(a, c).predict(b)
print("wrong:", round(accuracy_score(d, guess), 2))
print("caught", ((guess == 1) & (d == 1)).sum(), "of", d.sum())
```

*It prints:*

```
wrong: 0.97
caught 245 of 247
```

**Robot** `k3` First, I copied the leavers. Then I split them into learning and exam. Then I trained a forest. That's many small decision trees that vote together.

**DEV_O** `k4` Listen. Say the first two steps again, slowly.

**Robot** `k5` First I copied. Then I split...

*On the board:* worker 41, copied 5 times. Three copies fall into LEARN, two into EXAM

**DEV_O** `k6` Okay. Here's a worker. You make five copies. Then you shuffle, and you split. Where do the copies go?

**Robot** `k7` Some go to learning. And some go to... the exam. Oh no.

**DEV_O** `k8` The same person is on both sides. The model isn't clever. It just recognizes a face that it already saw.

**Robot** `k9` I gave it the exam questions a day early!

**DEV_O** `k10` That's called data leakage. And the rule is short. Split first. Then copy, and only in the learning part.

*We type:*

```python
study, exam = train_test_split(X_train.index, test_size=0.2,
                stratify=y_train, random_state=42)
a, c = copy_leavers(X_train.loc[study], y_train[study])
guess = forest.fit(a, c).predict(X_train.loc[exam])
print("right:", round(accuracy_score(y_train[exam], guess), 2))
print("caught", ((guess == 1) & (y_train[exam] == 1)).sum(),
      "of", y_train[exam].sum())
```

*It prints:*

```
right: 0.86
caught 11 of 38
```

**DEV_O** `k11` So let's do it right. We split the learning workers, we copy only inside the study part, and we test on people that the model has never seen.

**Robot** `k12` Eighty six percent. And we caught eleven, out of thirty eight.

**DEV_O** `k13` From catching almost everybody, to catching eleven out of thirty eight. That's the difference between a dream and the truth. If you remember one thing from this chapter, take this. Split first, copy later.

---

## Chapter 12: The ROC Curve

**DEV_O** `l1` So far, we drew the line at zero point five. But why there? Why not lower, or higher?

*On the board:* five workers on a risk ruler. L 90, S 70, L 50, S 30, S 10. A sliding line. Next to it, an empty square chart

**DEV_O** `l2` Here are five workers, sorted by risk. The red ones really left. They have ninety, and fifty. The blue ones stayed. They have seventy, thirty, and ten.

**DEV_O** `l3` Now I slide the line, from the top to the bottom. Every time I pass a leaver, I draw one step up. Every time I pass somebody who stayed, I draw one step to the right. You tell me the steps.

**Robot** `l4` Ninety left. Up! Seventy stayed. Right! Fifty left. Up! Thirty, right. And ten, right!

**DEV_O** `l5` And that staircase is called the ROC curve. Up is good, because you caught somebody. Right is bad, because it's a false alarm. So a great model goes straight up first, and hugs the top left corner.

**Robot** `l6` And a bad one?

**DEV_O** `l7` A model that throws a coin goes up and right equally. That's the diagonal.

**DEV_O** `l8` We can turn the curve into one number. Put every leaver next to every person who stayed. How often does the leaver have the higher risk? The ninety first.

**Robot** `l9` Ninety beats seventy, thirty, and ten. Three wins!

**DEV_O** `l10` And the fifty?

**Robot** `l11` It loses against seventy. But it beats thirty and ten. Two wins!

**DEV_O** `l12` So five wins. Out of how many pairs?

**Robot** `l13` Two leavers, times three who stayed. Six pairs. Five out of six is about zero point eight three!

**DEV_O** `l14` That's called the area under the curve. A U C. One is perfect. And zero point five is a coin.

*We type:*

```python
from sklearn.metrics import RocCurveDisplay

RocCurveDisplay.from_predictions(y_train, fair_risk)
```

*It draws:*

![roc](nb_img/roc.png)

**DEV_O** `l15` Okay. Now with our real workers. We give it the true answers, and the risk. Not yes or no. The risk itself.

**Robot** `l16` It has so many little steps that it looks like a curve!

*We type:*

```python
from sklearn.metrics import roc_auc_score

print("plain   ", round(roc_auc_score(y_train, risk), 2))
print("balanced", round(roc_auc_score(y_train, fair_risk), 2))
```

*It prints:*

```
plain    0.83
balanced 0.82
```

**DEV_O** `l17` And now a surprise. Compare the shy model with the balanced one.

**Robot** `l18` Zero point eight three, and zero point eight two. They're the same! But balancing helped us so much!

**DEV_O** `l19` It made the model louder. It didn't make it smarter. It sorts the workers almost the same way as before. It just rings the alarm earlier.

**DEV_O** `l20` Many people get this wrong, so say it once with me. Balancing moves the line. It doesn't add knowledge.

---

## Chapter 13: The Race

*Scene:* a race track. A tree, a small forest, and a ruler with running shoes.

**Robot** `m1` We only tried one model. What if another one is better?

**DEV_O** `m2` Then let's race them. The same workers, the same practice exam, and the same score. The A U C. That's the only fair way.

*We type:*

```python
from sklearn.tree import DecisionTreeClassifier

racers = {
    "one tree": DecisionTreeClassifier(
        class_weight="balanced", random_state=0),
    "forest": RandomForestClassifier(300, random_state=0,
        class_weight="balanced"),
    "logistic": fair}
for name, model in racers.items():
    auc = roc_auc_score(y_train, practice(model))
    print(name, round(auc, 2))
```

*It prints:*

```
one tree 0.61
forest 0.81
logistic 0.82
```

**DEV_O** `m3` In lane one, a single decision tree. It asks yes or no questions, one after the other. In lane two, a forest. Three hundred trees that vote. And in lane three, our logistic regression.

**Robot** `m4` Come on, forest! Three hundred against one!

**Robot** `m5` The tree, zero point six one. The forest, zero point eight one. And logistic regression, zero point eight two. The simple one won!

**DEV_O** `m6` By a hair. I would call it a draw with the forest. But when two models are equally good, take the simpler one. It's faster, and easier to explain to your boss.

*We type:*

```python
from sklearn.model_selection import GridSearchCV

search = GridSearchCV(fair,
    {"logisticregression__C": [0.001, 0.01, 0.1, 1, 10]},
    cv=piles, scoring="roc_auc")
search.fit(X_train, y_train)
best = search.best_estimator_
print(search.best_params_, round(search.best_score_, 2))
```

*It prints:*

```
{'logisticregression__C': 0.1} 0.82
```

**DEV_O** `m7` One more thing that every project needs. Tuning. Models have knobs. This one is called C. It decides how freely the model may use big points.

**Robot** `m8` Like a leash for a dog!

**DEV_O** `m9` Yes. A small C is a short leash. We don't guess the best length. Grid search tries five of them, on the practice exam, and keeps the best.

**Robot** `m10` It chose zero point one. And the score is... zero point eight two. The same as before!

**DEV_O** `m11` And that's normal. Beginners spend days on the knobs. Good clues help much more than good knobs.

---

## Chapter 14: Where Do We Draw The Line?

**DEV_O** `n1` Our model gives a risk. But somebody has to decide when the alarm rings. That's you.

*We type:*

```python
best_risk = practice(best)
for line in [0.3, 0.5, 0.7]:
    alarm = best_risk >= line
    missed = (~alarm & (y_train == 1)).sum()
    false = (alarm & (y_train == 0)).sum()
    print(line, "chats", alarm.sum(), "missed", missed,
          "false alarms", false)
```

*It prints:*

```
0.3 chats 590 missed 27 false alarms 427
0.5 chats 386 missed 52 false alarms 248
0.7 chats 186 missed 83 false alarms 79
```

**DEV_O** `n2` So we try three lines. And we count the chats that H R must have, the leavers that we miss, and the false alarms.

**Robot** `n3` At zero point three, we only miss twenty seven. But we need five hundred and ninety chats!

**DEV_O** `n4` That's half of all the workers we learn from. And at zero point seven?

**Robot** `n5` Only one hundred and eighty six chats. But we miss eighty three.

**DEV_O** `n6` There's no perfect line. If you have a lot of time, go lower. If you have very little time, go higher. Let's say that our team can manage about four hundred chats.

**Robot** `n7` Then we take zero point five. Three hundred and eighty six chats, and we miss fifty two.

**DEV_O** `n8` Good. We decide this now, before we open the envelope. Because after you've seen the exam, it's too late to change your answers.

---

## Chapter 15: Open The Envelope

*Scene:* the classroom, quiet. The envelope lies on the table. A drum roll.

**Robot** `o1` I'm nervous. I'm a machine, and I'm nervous.

**DEV_O** `o2` Two hundred and ninety four workers that our model has never seen. Forty seven of them left. We open this once, and we accept what it says.

*We type:*

```python
best.fit(X_train, y_train)
final_risk = best.predict_proba(X_test)[:, 1]
print("AUC", round(roc_auc_score(y_test, final_risk), 2))
ConfusionMatrixDisplay.from_predictions(
    y_test, final_risk >= 0.5,
    display_labels=["stayed", "left"])
```

*It prints:*

```
AUC 0.8
```

*It draws:*

![final](nb_img/final.png)

**DEV_O** `o3` We fit on all the learning workers. Then we predict the envelope.

**Robot** `o4` The A U C is zero point eight. In practice, it was zero point eight two!

**DEV_O** `o5` Almost the same. That's what you want to see. It means our practice was honest.

**Robot** `o6` And we caught thirty one, out of forty seven! We missed sixteen. And there are fifty three false alarms.

**DEV_O** `o7` So we found about two out of three. And the accuracy is seventy seven percent.

**Robot** `o8` That's lower than my lazy A.I.! It had eighty four!

**DEV_O** `o9` And how many leavers did your lazy A.I. find?

**Robot** `o10` Zero.

**DEV_O** `o11` Which one do you want in your company?

**Robot** `o12` This one. I'm deleting mine.

---

## Chapter 16: Which Clue Matters Most?

*Scene:* a kitchen. A big pot of soup. Jars with labels: OVERTIME, AGE, INCOME, JOB

**DEV_O** `p1` Your boss will ask one question. Why do people leave? So let's find out which clue the model really needs.

**DEV_O** `p2` How do you find out which ingredients matter in your soup? You cook it again, without that ingredient. And then you taste it.

**Robot** `p3` No salt... Bleh! Salt matters! No parsley... I don't notice anything.

**DEV_O** `p4` We do exactly that. Take out one clue, train again, and see how much the score falls. If it falls a lot, the clue was very important. This is a kind of sensitivity analysis.

*We type:*

```python
from sklearn.model_selection import (cross_validate,
                                     RepeatedStratifiedKFold)
many = RepeatedStratifiedKFold(n_splits=5, n_repeats=3,
                               random_state=0)
def score(X):
    s = cross_validate(best, X, y_train, cv=many,
                       scoring=["accuracy", "roc_auc"])
    return (s["test_accuracy"].mean() * 100,
            s["test_roc_auc"].mean() * 100)

full = score(X_train)
rows = {}
for clue in workers.columns.drop("left"):
    gone = [c for c in clues if c.split("_")[0] == clue]
    less = score(X_train.drop(columns=gone))
    rows[clue] = [full[0] - less[0], full[1] - less[1]]
lost = pd.DataFrame(rows, index=["accuracy", "AUC"]).T
lost.sort_values("AUC", ascending=False).round(1).head(6)
```

*It prints:*

```
 accuracy AUC
OverTime 1.8 4.2
JobRole 0.2 1.2
EnvironmentSatisfaction 0.0 1.0
BusinessTravel -0.3 1.0
JobSatisfaction -0.2 0.9
YearsSinceLastPromotion 0.0 0.8
```

**DEV_O** `p5` This is the longest cell today, so let's go slowly. Score gives us the accuracy and the A U C. We repeat the practice exam three times with new shuffles, so that luck plays a small role.

**DEV_O** `p6` Then we come to the loop. For every clue, we take it out, with all of its switches. We score again. And we write down what we lost. Then we sort, and we look at the top six. It takes a moment, so get a coffee.

**Robot** `p7` Overtime! Without it, we lose one point eight points of accuracy, and four point two points of A U C!

**DEV_O** `p8` And the second one is the job role.

**Robot** `p8b` Only zero point two, and one point two!

**DEV_O** `p8c` So overtime is the salt.

**Robot** `p9` But look, some of them are minus! Without business travel, the accuracy went up!

**DEV_O** `p10` By zero point three. That's so small that it's probably just luck. When a change is tiny, don't tell a story about it.

*We type:*

```python
lost.loc[["MonthlyIncome", "JobLevel"]].round(1)
```

*It prints:*

```
 accuracy AUC
MonthlyIncome 0.0 -0.1
JobLevel 0.3 0.0
```

**Robot** `p11` Wait. Where is the money? Where is the income?

**DEV_O** `p12` Look it up. Without the income, the A U C doesn't fall at all.

**Robot** `p13` So people don't care about money?!

**DEV_O** `p14` Careful. Imagine two witnesses who saw the same thing. You send one home. What do you lose?

**Robot** `p15` Nothing. The other one tells me the same story.

**DEV_O** `p16` The income has other witnesses in the table. The job level, for example. A higher level usually means a higher salary. So this test doesn't say that income is useless. It says that the model can manage without it.

---

## Chapter 17: What If?

**DEV_O** `q1` The last test asks, what happens if we change one clue? We take the workers from the envelope, and we make two imaginary worlds. In one, nobody works overtime. In the other, everybody does. And nothing else changes.

*We type:*

```python
for switch in [0, 1]:
    world = X_test.copy()
    world["OverTime_Yes"] = switch
    print(switch, best.predict_proba(world)[:, 1].mean().round(2))
```

*It prints:*

```
0 0.28
1 0.54
```

**Robot** `q2` With no overtime, the average risk is zero point two eight. With overtime, zero point five four! It almost doubles!

**DEV_O** `q3` So the model reacts strongly to overtime. But two warnings. First, we balanced the model, so it's louder than real life. This is a risk score. It isn't the real chance that somebody leaves.

**DEV_O** `q4` And second, this is what the model believes. It isn't proof that overtime makes people leave. To prove that, you would have to change the overtime in a real company, and watch.

**Robot** `q5` So I tell my boss, look at the overtime first. But I don't say, it's a hundred percent sure.

**DEV_O** `q6` Yeah, that's how a good data scientist talks.

---

## Chapter 18: Keep Your Model

*We type:*

```python
import joblib

joblib.dump(best, "leaver_model.joblib")
model = joblib.load("leaver_model.joblib")
one = X_test.iloc[[int(final_risk.argmax())]]
print("risk", model.predict_proba(one)[0, 1].round(2))
```

*It prints:*

```
risk 0.99
```

**DEV_O** `r1` Last cell. Joblib saves the model in a file. Tomorrow, you load it again, and you don't have to train it. And let's ask about one worker, the one with the highest risk in the envelope.

**Robot** `r2` Zero point nine nine! Somebody bring this person a coffee! Quickly!

**DEV_O** `r3` Yes. A coffee, and an honest question. The model should start a conversation. It should not decide who gets fired, or who gets promoted.

*Scene:* the whole project as a road on the board, one stop for every chapter

**DEV_O** `r4` Look at what we built today. You cleaned a table. You hid an exam. You beat a lazy model. You balanced the classes, and you avoided the trap. You read a confusion matrix and a ROC curve. And you found the clue that matters.

**DEV_O** `r5` Now it's your turn. Take the forest, and send it through the same steps. Does it catch more than thirty one? Write your answers in the comments.

**Robot** `r6` And I went back to H R. I asked everybody how they are. And do you know what they said?

**DEV_O** `r7` What?

**Robot** `r8` Nobody ever asked before.

**DEV_O** `r9` See you in the next one.

**Robot** `r10` Wait. Am I conscious yet?

**DEV_O** `r11` You still have the stamp in your hand.

**Robot** `r12` He stays!
