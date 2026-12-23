"""
script.py - every word.  id SPEAKER text      D = DEV_O (your recorded voice), R = robot (Edge TTS).
"= title" starts a chapter.   "> CODE key" = that notebook cell is typed now.   "> BOARD ..." / "> SCENE ..." = what we see.   ~ = a longer pause.
Every number comes from the notebook (nb.json) or from a tiny sum worked out on the board. check_script.py tests them.
"""
TEXT = """
= My AI Is 84% Right And Useless
> SCENE an office. The robot wears a tie and a badge: HR. Desks behind him are slowly getting empty.
a1 R I got a job! I work in H R now. I built an A.I. that knows who is going to quit. And it's right eighty four percent of the time!
a2 D Eighty four percent, on your first day? Show me.
a3 R Ask it about anybody!
a4 D Okay. The guy who's packing his desk?
a5 R He stays!
a6 D How about the woman holding a goodbye cake?
a7 R She stays!~
a8 D Robot, does it ever say somebody leaves?~
a9 R No. Why would it? It's right eighty four percent of the time!~
a10 D Today we fix this. You and I are going to build a real machine learning project, from an empty notebook to a finished model. You type every line with me.
a11 D You'll learn why a high score can lie to you, how to balance your data, how to read a confusion matrix and a ROC curve, and how to find out which clue really matters.
a12 D You don't need to know any machine learning. If you can add and multiply, you're ready.
a13 R And if you can't, sit next to me.~

= Open The File
> SCENE the notebook fills the screen. The robot sits in the corner at his own small laptop.
b1 D Open the empty notebook. The link is in the description. It runs in your browser with Google Colab, so you don't need to install anything. Also, I have added a little code snippet you can copy, in the description, that loads the HR dataset that we are going to be working with. So you just copy that, paste it inside your notebook, and run it.
b2 D Here's how it works. We're going to be doing all of the coding for this project right in this video. You can pause the video to follow up with your code. Ensure you're typing all of the code, because your fingers learn faster than your eyes.
> CODE load
b3 D Okay, first we import pandas. Pandas is a tool in Python that helps us work with tables. Then we read the file, and we call the table workers. And head shows us the first five rows.
b4 R One row is one worker!
b5 D Yes. One column is one fact about that worker. The age. The job. How far they live from work.
> CODE shape
b6 D How big is the table? Type workers dot shape. One thousand, four hundred and seventy workers, and thirty five columns.
b8 R It says here that I B M made this data up, so that people can practise. Nobody in here is real. Good! I was starting to worry about the guy with the desk.~
> CODE count
b9 D Now the column we care about. Attrition. It's a fancy word for, this person left the company. Value counts will count each answer for us.
b10 D From the data, we can see that one thousand, two hundred and thirty three people stayed, and two hundred and thirty seven left.
b11 R So most people stay. That's why I always say, he stays!
b12 D And that's exactly your problem. Remember these two numbers. One big group, one small group. We call that an imbalanced dataset.~

= Clean The Table
c1 D Okay. Before we learn anything, we clean the data. We ask some questions. Is something missing? Is something useless? And is something written in a way that the machine can't read?
> CODE missing
c2 D Question one. Isna means, is it empty? Then we add up all the empty boxes. The first sum counts every column, and the second one adds the columns together.
c3 R Zero! Nothing is missing!
c4 D Well, enjoy it. In real life, that almost never happens. You are always going to find something missing inside of your data. Always.~
> CODE same
c5 D Question two. Is there a column where everybody has the same answer? Nunique counts the different answers in a column. If it's one, everybody is the same.
c6 R Employee count, over eighteen, and standard hours.
c7 D If every worker has the same answer, can it help you to tell them apart?
c8 R It's like describing a thief and saying, he had a head.~
> CODE drop
c9 D Perfect. So those three go out. And the employee number goes out too. It's only a name tag.
c10 D Then we make a new column, called left. It's one if the person left, and zero if they stayed. Machines like numbers more than yes and no. And now we don't need the old column.
c11 D You can go ahead and check the shape again. It should have thirty one columns, which gives us thirty clues and one answer. So this is our features and target vector.~

= Look Before You Learn
d1 D Now be a detective. Before you ask a machine, look for yourself. My first suspect is overtime. So you're looking for clues that will really make employees leave the company.
> CODE overtime
d2 D Group by overtime. That makes two piles, the people with overtime, and the people without. And in each pile, we take the average of left.
d3 R The average of zeros and ones? What does that even mean?
> BOARD ten little workers, 0 0 0 0 0 0 0 1 1 1, sum 3, 3 / 10 = 30%
d4 D Good question. Take ten workers. Three left, so three ones. And the rest are zeros. Add them up.
d5 R Three!
d6 D Then divide by ten workers.
d7 R Zero point three. Oh! It's thirty percent! The average is the part that left!
d8 D Yeah, that's the trick. Now read the results.
d9 R Without overtime, ten percent left. With overtime, thirty one percent!~
d10 D Three times as many. That's a strong clue. Now let's try another one. How happy are they with the job? One is low, four is very high. This time, we ask for a chart.
> CODE bars
d11 R The unhappy people leave more!
d12 D Yes. Twenty three percent of the least happy people left. And eleven percent of the happiest people. Be careful, though. This shows that two things go together. It doesn't prove that one causes the other.~

= Words Become Switches
e1 R Okay, enough looking. I'm ready to train! I'll give it the whole table. And run!
> CODE oops
e2 R Aaah! Red! It's angry with me!
e3 D Everybody gets red errors, every single day. You don't need to read all of it. Just go to the last line.
e4 R Could not convert string to float. Travel rarely.
e5 D A string is a piece of text. A float is a number. So the machine is telling you, hey, I found the words travel rarely, and I can't do math with words.
e6 R That was our question three! Something that the machine can't read!~
> BOARD one column BusinessTravel becomes switches. rarely 0 1, frequently 1 0, never 0 0
e7 D So we turn words into switches. This particular worker travels a lot. So the switch called frequently is one, and the switch called rarely is zero.
e8 R And somebody who never travels?
e9 D Both switches are off. Zero, zero. So we don't need a third switch. That's why we say, drop first.
> CODE switch
e10 D Get dummies builds all the switches for us. We take out the answer, left, and we keep it on its own. Now we have forty four columns, and every one of them is a number.~

= Hide The Final Exam
f1 D If a teacher gives you the exam questions a day early, and you get everything right, are you clever?
f2 R I'm lucky.
f3 D Exactly. So we take one worker out of five, and we hide them inside an envelope. The model never sees them, until the very end.
> CODE split
f4 D Train test split does that. Test size, zero point two, is one out of five. And random state is the number of the shuffle. Use forty two, and you get the same workers as our example here.
f5 D And this word is very important. Stratify. We have few leavers. With bad luck, almost all of them could land on one side. Stratify keeps the mix the same on both sides.
f6 R One thousand, one hundred and seventy six to learn from. And two hundred and ninety four in the envelope. With forty seven leavers inside.
f7 D Yeah. Close it. Hands off.~
> BOARD five piles, the test pile moves from 1 to 5
f8 D But we need to practice. So we cut the learning workers into five piles. We learn from four, and we test on the last one. Then we swap, until every pile was the test once.
f9 R So everybody gets a practice score, from a model that never saw them!
f10 D Yep. That's cross validation, and you just explained it better than most textbooks.
> CODE exam
f11 D We write it once, as a function called practice. Give it a model, and it gives back a risk for every worker. Zero means, very calm. One means, almost out of the door.~

= The Lazy Robot
> SCENE the office again. The robot has a big stamp: STAYS.
g1 D Now let's test your first A.I. The one that says, everybody stays. It has a name in the code. Dummy classifier.
g2 R Dummy?!
g3 D It's the real name, I promise.
> CODE lazy
g4 D Two numbers. How often is it right? And how many leavers did it catch?
g5 R Accuracy, zero point eight four. I told you! And leavers caught... zero.~
> BOARD a smoke alarm that never rings. Quiet nights: right. Fire: silent
g6 D Imagine a smoke alarm that never rings. Most nights there's no fire. So most nights, it's actually right.
g7 R And on the one night with a fire...
g8 D It says nothing. This is the biggest trap in the whole project. When one group is small, you can ignore it, and still get a beautiful score.
g9 D So from now on, eighty four percent is not good. It's just what you get for doing nothing.~

= The First Real Model
h1 D Now, a model that really looks at the clues. It's called logistic regression, and it works with points.
> BOARD start -2, overtime +2, loves the job -2. A ruler from 0% to 100%, S shape
h2 D These are small numbers that I made up. Everybody starts with minus two points. Overtime adds two. And loving your job takes away two.
h3 R So with overtime, I have minus two, plus two. Zero points!
h4 D Zero points means fifty fifty. Nobody knows. Now add another problem. A boss who shouts, for two more points.
h5 R Plus two! That's about eighty eight percent!
h6 D And without any problems, minus two is about twelve percent. More points, more risk. But it never goes below zero percent, or above one hundred.
h7 D The machine's only job is to find the right points for every clue. It guesses, it checks how wrong it was, and it changes the points a little. Again and again.~
> CODE first
h8 D Now, the code. Make pipeline puts two steps in a row. The first step is the standard scaler.
h9 R What does it scale?
h10 D Income goes into the thousands. Job satisfaction goes from one to four. The scaler puts them all on the same kind of ruler, so a big number doesn't look important just because it is big.
h11 D The second step is the model. Then we send it to the practice exam. And if the risk is zero point five or more, we say, this person leaves.
h12 R Accuracy, zero point eight eight! We beat the lazy one!
h13 D By four points. But you know my next question.
h14 R How many did it catch?~

= The Confusion Matrix
i1 D To answer that, we need a better report card. Let's make one by hand first. It's a small company, with twenty workers.
> BOARD a 2 x 2 table, filled in box by box: 13, 3, 1, 3
i2 D Four of them will leave. Our alarm rings for six people. And three of those six really leave.
i3 R So three are caught! And three alarms were wrong.
i4 D Those are false alarms. Now, how many leavers did we miss?
i5 R Four left, and we caught three. We missed one!
i6 D And the other thirteen stayed, and the alarm was quiet. Four boxes. Caught, missed, false alarm, and quiet and right. That's the whole confusion matrix.
i7 R That's not confusing at all!~
i8 D Now three questions. First, accuracy. How often was it right?
i9 R Thirteen quiet ones, plus three caught. Sixteen out of twenty. Eighty percent!
i10 D And the lazy robot, who never rings? He is right about the sixteen who stay. That's eighty percent too.
i11 R The same score! But he caught nobody!
i12 D That's why accuracy isn't enough. Second question. Out of the four who left, how many did we catch?
i13 R Three out of four. Seventy five percent!
i14 D That's called recall. And the third question. When the alarm rings, how often is it true?
i15 R Six rings, three true. Fifty percent!
i16 D That's called precision. So, recall asks, did you find them all? Precision asks, can I trust your alarm?~
> CODE matrix
i17 D Now the real one. From predictions takes the true answers and our guesses, and it draws the four boxes.
i18 R We caught eighty two. And we missed one hundred and eight!
i19 D So our eighty eight percent model misses more than half of the people who leave.~
> CODE report
i20 D Let's put all three in one small function, called report. We will need it again. The accuracy, zero point eight eight. The precision, zero point seven one. And the recall, only zero point four three.
i21 R When it rings, it's usually right. But it's shy.
i22 D Yeah, it's shy. Let's give it some confidence.~

= Class Balancing
> SCENE a classroom. Eight loud kids shout STAY. Two quiet kids whisper leave.
j1 D Why is it shy? Imagine a vote. Eight kids shout, stay. Two kids whisper, leave. Who does the teacher hear?
j2 R The eight. I can't hear the other two at all.
j3 D The machine has the same problem. It wants a small total mistake. And the easiest way is to please the big group.~
> BOARD three ways: throw some away, make copies, turn up the volume
j4 D There are three ways to fix it. One. Send some of the loud kids home, until the groups are equal. That's called undersampling. But you throw away good data. That's the trade-off.
j5 D Two. Copy the quiet kids. That's called oversampling. It works, but there's a trap inside. I'll show you in a minute.
j6 D And three. Give the quiet kids a microphone. Yeah, you definitely hear them.
j7 R I like the microphone.
j8 D Me too. It's called class weights. Let's do it by hand. Eight stay, two leave. How loud must each leaver be, so that both groups are equally loud?
j9 R Eight divided by two. Four! Every leaver counts four times!
j10 D So before, missing both leavers cost two points. And now?
j11 R Two times four. Eight points! Ouch! Now I can't ignore them any more!~
j12 D In our real data, we have nine hundred and eighty six who stayed, and one hundred and ninety who left. So every leaver counts about five times.
> CODE balance
j13 D And in code, it's one small change. Class weight, equals, balanced. That's all. Now run the same report.
j14 R Recall went up! From zero point four three, to zero point seven four!
j15 D And the accuracy?
j16 R It fell. Zero point seven four. That's worse than the lazy robot! Did we break it?~
> CODE matrix2
j17 D Look at the boxes. Before, we caught eighty two leavers. And now?
j18 R One hundred and forty one! But there are also two hundred and fifty one false alarms.
j19 D That's the price. The alarm rings more, so it finds more, but it's also wrong more often. Is that worth it?
j20 D Think about what happens when it rings. Nobody gets fired. Somebody just asks, hey, how are you doing? Is there something we can make better?
j21 R So a false alarm is only a nice chat.
j22 D Well, and a missed leaver is an empty desk. Yeah, I'd rather have a few chats too many. But if every alarm was expensive, I'd choose differently.~

= The 97% Trap
> SCENE the robot at night, with a photocopier. Copies of the same worker everywhere.
k1 R I couldn't sleep, so I tried the copies! I copied the quiet kids until the groups were equal. And look! Ninety seven percent! I caught two hundred and forty five leavers, out of two hundred and forty seven!
k2 D Hmm. When a score looks too good, don't celebrate. Get suspicious. Show me your code.
> CODE trap
k3 R First, I copied the leavers. Then I split them into learning and exam. Then I trained a forest. That's many small decision trees that vote together.
k4 D Listen. Say the first two steps again, slowly.
k5 R First I copied. Then I split...~
> BOARD worker 41, copied 5 times. Three copies fall into LEARN, two into EXAM
k6 D Okay. Here's a worker. You make five copies. Then you shuffle, and you split. Where do the copies go?
k7 R Some go to learning. And some go to... the exam. Oh no.
k8 D The same person is on both sides. The model isn't clever. It just recognizes a face that it already saw.
k9 R I gave it the exam questions a day early!
k10 D That's called data leakage. And the rule is short. Split first. Then copy, and only in the learning part.~
> CODE trap2
k11 D So let's do it right. We split the learning workers, we copy only inside the study part, and we test on people that the model has never seen.
k12 R Eighty six percent. And we caught eleven, out of thirty eight.
k13 D From catching almost everybody, to catching eleven out of thirty eight. That's the difference between a dream and the truth. If you remember one thing from this chapter, take this. Split first, copy later.~

= The ROC Curve
l1 D So far, we drew the line at zero point five. But why there? Why not lower, or higher?
> BOARD five workers on a risk ruler. L 90, S 70, L 50, S 30, S 10. A sliding line. Next to it, an empty square chart
l2 D Here are five workers, sorted by risk. The red ones really left. They have ninety, and fifty. The blue ones stayed. They have seventy, thirty, and ten.
l3 D Now I slide the line, from the top to the bottom. Every time I pass a leaver, I draw one step up. Every time I pass somebody who stayed, I draw one step to the right. You tell me the steps.
l4 R Ninety left. Up! Seventy stayed. Right! Fifty left. Up! Thirty, right. And ten, right!
l5 D And that staircase is called the ROC curve. Up is good, because you caught somebody. Right is bad, because it's a false alarm. So a great model goes straight up first, and hugs the top left corner.
l6 R And a bad one?
l7 D A model that throws a coin goes up and right equally. That's the diagonal.~
l8 D We can turn the curve into one number. Put every leaver next to every person who stayed. How often does the leaver have the higher risk? The ninety first.
l9 R Ninety beats seventy, thirty, and ten. Three wins!
l10 D And the fifty?
l11 R It loses against seventy. But it beats thirty and ten. Two wins!
l12 D So five wins. Out of how many pairs?
l13 R Two leavers, times three who stayed. Six pairs. Five out of six is about zero point eight three!
l14 D That's called the area under the curve. A U C. One is perfect. And zero point five is a coin.~
> CODE roc
l15 D Okay. Now with our real workers. We give it the true answers, and the risk. Not yes or no. The risk itself.
l16 R It has so many little steps that it looks like a curve!
> CODE auc
l17 D And now a surprise. Compare the shy model with the balanced one.
l18 R Zero point eight three, and zero point eight two. They're the same! But balancing helped us so much!
l19 D It made the model louder. It didn't make it smarter. It sorts the workers almost the same way as before. It just rings the alarm earlier.
l20 D Many people get this wrong, so say it once with me. Balancing moves the line. It doesn't add knowledge.~

= The Race
> SCENE a race track. A tree, a small forest, and a ruler with running shoes.
m1 R We only tried one model. What if another one is better?
m2 D Then let's race them. The same workers, the same practice exam, and the same score. The A U C. That's the only fair way.
> CODE race
m3 D In lane one, a single decision tree. It asks yes or no questions, one after the other. In lane two, a forest. Three hundred trees that vote. And in lane three, our logistic regression.
m4 R Come on, forest! Three hundred against one!~
m5 R The tree, zero point six one. The forest, zero point eight one. And logistic regression, zero point eight two. The simple one won!
m6 D By a hair. I would call it a draw with the forest. But when two models are equally good, take the simpler one. It's faster, and easier to explain to your boss.~
> CODE tune
m7 D One more thing that every project needs. Tuning. Models have knobs. This one is called C. It decides how freely the model may use big points.
m8 R Like a leash for a dog!
m9 D Yes. A small C is a short leash. We don't guess the best length. Grid search tries five of them, on the practice exam, and keeps the best.
m10 R It chose zero point one. And the score is... zero point eight two. The same as before!
m11 D And that's normal. Beginners spend days on the knobs. Good clues help much more than good knobs.~

= Where Do We Draw The Line?
n1 D Our model gives a risk. But somebody has to decide when the alarm rings. That's you.
> CODE line
n2 D So we try three lines. And we count the chats that H R must have, the leavers that we miss, and the false alarms.
n3 R At zero point three, we only miss twenty seven. But we need five hundred and ninety chats!
n4 D That's half of all the workers we learn from. And at zero point seven?
n5 R Only one hundred and eighty six chats. But we miss eighty three.
n6 D There's no perfect line. If you have a lot of time, go lower. If you have very little time, go higher. Let's say that our team can manage about four hundred chats.
n7 R Then we take zero point five. Three hundred and eighty six chats, and we miss fifty two.
n8 D Good. We decide this now, before we open the envelope. Because after you've seen the exam, it's too late to change your answers.~

= Open The Envelope
> SCENE the classroom, quiet. The envelope lies on the table. A drum roll.
o1 R I'm nervous. I'm a machine, and I'm nervous.
o2 D Two hundred and ninety four workers that our model has never seen. Forty seven of them left. We open this once, and we accept what it says.
> CODE final
o3 D We fit on all the learning workers. Then we predict the envelope.
o4 R The A U C is zero point eight. In practice, it was zero point eight two!
o5 D Almost the same. That's what you want to see. It means our practice was honest.
o6 R And we caught thirty one, out of forty seven! We missed sixteen. And there are fifty three false alarms.
o7 D So we found about two out of three. And the accuracy is seventy seven percent.
o8 R That's lower than my lazy A.I.! It had eighty four!~
o9 D And how many leavers did your lazy A.I. find?
o10 R Zero.
o11 D Which one do you want in your company?
o12 R This one. I'm deleting mine.~

= Which Clue Matters Most?
> SCENE a kitchen. A big pot of soup. Jars with labels: OVERTIME, AGE, INCOME, JOB
p1 D Your boss will ask one question. Why do people leave? So let's find out which clue the model really needs.
p2 D How do you find out which ingredients matter in your soup? You cook it again, without that ingredient. And then you taste it.
p3 R No salt... Bleh! Salt matters! No parsley... I don't notice anything.
p4 D We do exactly that. Take out one clue, train again, and see how much the score falls. If it falls a lot, the clue was very important. This is a kind of sensitivity analysis.~
> CODE remove
p5 D This is the longest cell today, so let's go slowly. Score gives us the accuracy and the A U C. We repeat the practice exam three times with new shuffles, so that luck plays a small role.
p6 D Then we come to the loop. For every clue, we take it out, with all of its switches. We score again. And we write down what we lost. Then we sort, and we look at the top six. It takes a moment, so get a coffee.~
p7 R Overtime! Without it, we lose one point eight points of accuracy, and four point two points of A U C!
p8 D And the second one is the job role.
p8b R Only zero point two, and one point two!
p8c D So overtime is the salt.
p9 R But look, some of them are minus! Without business travel, the accuracy went up!
p10 D By zero point three. That's so small that it's probably just luck. When a change is tiny, don't tell a story about it.~
> CODE income
p11 R Wait. Where is the money? Where is the income?
p12 D Look it up. Without the income, the A U C doesn't fall at all.
p13 R So people don't care about money?!
p14 D Careful. Imagine two witnesses who saw the same thing. You send one home. What do you lose?
p15 R Nothing. The other one tells me the same story.
p16 D The income has other witnesses in the table. The job level, for example. A higher level usually means a higher salary. So this test doesn't say that income is useless. It says that the model can manage without it.~

= What If?
q1 D The last test asks, what happens if we change one clue? We take the workers from the envelope, and we make two imaginary worlds. In one, nobody works overtime. In the other, everybody does. And nothing else changes.
> CODE whatif
q2 R With no overtime, the average risk is zero point two eight. With overtime, zero point five four! It almost doubles!
q3 D So the model reacts strongly to overtime. But two warnings. First, we balanced the model, so it's louder than real life. This is a risk score. It isn't the real chance that somebody leaves.
q4 D And second, this is what the model believes. It isn't proof that overtime makes people leave. To prove that, you would have to change the overtime in a real company, and watch.
q5 R So I tell my boss, look at the overtime first. But I don't say, it's a hundred percent sure.
q6 D Yeah, that's how a good data scientist talks.~

= Keep Your Model
> CODE save
r1 D Last cell. Joblib saves the model in a file. Tomorrow, you load it again, and you don't have to train it. And let's ask about one worker, the one with the highest risk in the envelope.
r2 R Zero point nine nine! Somebody bring this person a coffee! Quickly!
r3 D Yes. A coffee, and an honest question. The model should start a conversation. It should not decide who gets fired, or who gets promoted.~
> SCENE the whole project as a road on the board, one stop for every chapter
r4 D Look at what we built today. You cleaned a table. You hid an exam. You beat a lazy model. You balanced the classes, and you avoided the trap. You read a confusion matrix and a ROC curve. And you found the clue that matters.
r5 D Now it's your turn. Take the forest, and send it through the same steps. Does it catch more than thirty one? Write your answers in the comments.
r6 R And I went back to H R. I asked everybody how they are. And do you know what they said?
r7 D What?
r8 R Nobody ever asked before.~
r9 D See you in the next one.
r10 R Wait. Am I conscious yet?
r11 D You still have the stamp in your hand.
r12 R He stays!
"""
# where each part happens: stage = office, kitchen ... | note = the notebook | board = the chalkboard
PARTS = dict(a1='stage', b1='note', c1='note', d1='note', d3='board', d8='note', e1='note', e7='board', e10='note', f1='board', f4='note', f8='board', f11='note', g1='stage', g4='note', g6='board', h1='board', h8='note',
    i1='board', i17='note', j1='board', j13='note', j19='board', k1='stage', k3='note', k6='board', k11='note', l1='board', l15='note', l19='board', m1='board', m3='note', n1='note', o1='stage', o3='note', o9='board',
    p1='stage', p5='note', p14='board', q1='board', q2='note', q3='board', r1='note', r4='board', r6='stage')
SHOW = {'H R': 'HR', 'A U C': 'AUC', 'I B M': 'IBM', 'A.I.': 'AI', 'hr dot csv': 'hr.csv', 'workers dot shape': 'workers.shape'}      # on screen
SAY = {'H R': 'H.R.', 'A U C': 'A.U.C.'}                                                                                                # said by the robot
def swap(t, d):
    for a, b in d.items(): t = t.replace(a, b)
    return t
def lines(extra=.3):
    out, n = [], 0
    for raw in TEXT.strip().split('\n'):
        raw = raw.strip()
        if not raw or raw[0] == '>': continue
        if raw[0] == '=':
            n += 1
            if n > 1: out.append(('ch%d' % n, 'CARD', raw[2:], None, 0))                       # the first chapter opens cold
            continue
        i, w, t = raw.split(' ', 2); gap = extra
        while t.endswith('~'): t = t[:-1]; gap += .5
        out.append((i, {'D': 'TEACHER', 'R': 'MODEL'}[w], swap(t, SHOW), swap(t, SAY) if w == 'R' else t, gap))
    return out
