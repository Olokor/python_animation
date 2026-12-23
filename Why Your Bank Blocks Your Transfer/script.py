"""
script.py - every word of the lesson "Why Your Bank Blocks Your Transfer".
One row per line:  id SPEAKER text     T = teacher (DEV_O records these), R = robot (TTS).  "= title" starts a chapter.
~ at the end = a longer pause. The ids are the same as in the recording plan, so recorded files map straight in:
voice/T03-05.m4a -> line T03-05.
"""
SAY = {'scikit-learn': 'sigh kit learn', 'A I': 'A.I.', '2 a.m.': 'two A M', '2 am': 'two A M'}
TEXT = """
R00-01 R I built a fraud detector for a bank. It is ninety-seven point nine percent accurate!
T00-01 T Wow. So tell us, how many fraudsters did it catch?
R00-02 R Zero.~
T00-02 T Zero? Hmm.
T00-03 T Well, today you'll see how machine learning models can have a very good accuracy and still be completely useless. Also, you'll see why your bank blocked a particular transaction you made. And lastly, you'll train a small fraud detection model in Python yourself.
T00-04 T And maybe we'll just fix the AI detector model as well. So let's jump right in.~

= Blocked at the Worst Moment
T01-01 T Let's look at a typical scenario. You just moved into a new apartment. Your new landlord is already expecting his money. Yeah. You send him 350 thousand for rent...
T01-02 T ...and your bank says: transaction declined. Suspicious activity.
R01-01 R But it was your money! Your rent!
T01-03 T Exactly. It's your money. Well, here is what happened behind the scenes. Somewhere inside the bank, a computer looked at that transfer and decided it looked like fraud.
R01-02 R How can a computer decide that? It doesn't even know you.
T01-04 T Yes, the computer does not know you. But it has seen millions of past transfers. Some honest, and some fraudulent. And it learned what fraud usually looks like.
T01-05 T This is one of the most common jobs in machine learning. It is called classification: looking at something and putting it in the particular box it belongs to. In this case, there are only two boxes. Honest, or fraud.
R01-03 R Like sorting oranges into good ones and bad ones?
T01-06 T Yes, you're right. In this case, we have one question with two box options. Allow the transaction, or block it.~

= The Lazy Detector
T02-01 T Let's look at some real world data. Imagine one bank, on a particular day, having 5,000 transactions.
T02-02 T Out of those 5,000 transactions, how many do you think were fraud?
R02-01 R Half? Two thousand five hundred?
T02-03 T Oh. That was not even close. Only 104 transactions were actually fraudulent. That's about 2 out of every 100.
R02-02 R Oh. So fraud is rare.
T02-04 T Very right. And that's exactly what fooled your detector. Tell me again what your detector does.
R02-03 R It looks at each transfer and says... allow. Every time.
T02-05 T Hmm. Your detector just approves every transfer. And if you look at our data, 97 percent of our transfers are honest transactions. So it looks like your detector was 97 percent accurate.
R02-04 R Four thousand eight hundred and ninety six out of five thousand. Ninety-seven point nine percent, to be exact!
T02-06 T So it's right about all the honest transactions, and wrong about every single fraud. It caught zero out of 104 fraudulent transfers.
R02-05 R So my high score was a lie?
T02-07 T Well, not a lie. Just the wrong question. In this example, we have very few cases of fraudulent transfers. And in this kind of example, accuracy can look amazing even if the model does nothing at all. What that accuracy is showing us is just the honest cases, which are a large percentage of the data. 97 percent of the data are honest cases, and that is the accuracy our model is showing us. It did not even catch any fraudulent case.
T02-08 T So always ask a second question: of your rare cases, which is the fraudulent case in this example, how many did the model actually catch?
R02-06 R I'm going to call it my trust-everybody model.
T02-09 T So, lesson one for this video: accuracy means nothing if the case you are hunting is rare. Count the actual catches the model got.~

= Points for Suspicious Clues
T03-01 T Yeah, so how do we even catch fraud? Think like a bank officer. What makes a transfer look strange?
R03-01 R Someone sending money at two A M?
T03-02 T Good. Late at night. What else?
R03-02 R A brand new phone?
T03-03 T Yes. A phone that the bank has never seen before. Here's our list of five clues.
T03-04 T So these are the clues we are going to be working with in this example. Some clues are more suspicious than others, so let's give each one points. What these points mean is that some clues affect the chances of a transfer being fraud more than others. So let's give them some points.
T03-05 T So a new phone gets 3 points. Late night gets 2. A bigger amount gets 4. A new recipient gets 2. A different state gets 1.
R03-03 R So the big amount is the scariest one?
T03-06 T Well, in our example, yes. But if you think about it, when a transaction gets flagged as fraud, you often see a very large amount of money moving from one account to another. So banks want to check those kinds of transactions and make sure it's an honest transaction and not fraud. Now we add up the points for each transfer. First one: Tunde sends 5,000 naira to his mum, from his own phone, at 2 in the afternoon.
R03-04 R No clues at all. Zero points!
T03-07 T Next, someone opens Amaka's account on a new phone at 2 a.m., and sends 500 thousand to an account she has never paid before.
R03-05 R New phone, three. Late night, two. Big amount, four. New recipient, two. Three plus two plus four plus two... eleven points!
T03-08 T Hmm. Eleven. Very suspicious, right? Now you, paying your rent. Your own phone, in the afternoon. But 350 thousand naira is much more than you usually send, and it's going to a new landlord.
R03-06 R Big amount, four. New recipient, two. Six points.
T03-09 T Hmm. Okay. Six. Not zero, not eleven. Somewhere in the middle.
R03-07 R So is six fraud or not?
T03-10 T That's the big question. The points give every transfer a suspicion score. But a score alone doesn't block anything. We need a line.~

= Drawing the Line
T04-01 T Here's how it works. The bank picks a number. Any transfer that scores that number or above gets blocked. That number is called the threshold.
R04-01 R Threshold. Like the line at the door of a club.
T04-02 T Yep, that's right. Let's say the bank puts the line at 5 points. Tunde, zero points?
R04-02 R Allowed.
T04-03 T Amaka's account, eleven?
R04-03 R Blocked! Good, that was the thief.
T04-04 T And your rent, six?
R04-04 R Six is more than five... blocked. Oh no. That's you!
T04-05 T Yeah, that's me, at the end of the month, calling my bank. So, what if the bank moves the line up to 7?
R04-05 R Then your six is allowed! And the thief's eleven is still blocked.
T04-06 T Right. Higher line, fewer honest people blocked. So why not put the line really high? Like 12?
R04-06 R Then nobody gets blocked. Everybody is happy!
T04-07 T Well, that includes the thieves.
R04-07 R ...Oh.~
T04-08 T So the threshold is a dial. Turn it down: you catch more thieves, but you block more honest people. Turn it up: honest people pass, but so do thieves.~

= Two Kinds of Mistakes
T05-01 T Let's test our points on all 5,000 transfers, with the line in different places, serving as our threshold.
T05-02 T Using a threshold of 3, we caught 101 fraudulent transfers out of 104. Only 3 got away.
R05-01 R Amazing!
T05-03 T But we also blocked 804 honest people. These are people who were not supposed to be flagged as fraud, but our model is flagging them as fraud.
R05-02 R Eight hundred and four angry people calling the bank!
T05-04 T So let's change our threshold. Let's use 5 as our threshold. Using 5, we caught 93 fraudulent transfers, and we missed only 11 out of 104. And we blocked 179 honest people. Again, people who were not supposed to be blocked.
T05-05 T So let's use a threshold of 7 this time. Using 7, we caught 80 fraudulent transfers. We missed 24, and we blocked only 32 honest transfers.
T05-06 T So let's change the threshold again, and use 10. Using 10, we caught only 33 fraudulent transfers, and 71 thieves walked free. And we also blocked just one honest transfer.
R05-03 R So there is no perfect line?
T05-07 T Yep. No perfect line. Every line makes two kinds of mistakes. Blocking an honest person is a false alarm. Letting a thief through is a miss.
T05-08 T And the bank has to choose which mistake hurts more. A miss loses real money. A false alarm loses a customer's patience.
R05-04 R If I was the bank, I would hate both.
T05-09 T Well, every bank does hate this situation. So they pick a line somewhere in the middle. Now you know why your rent got blocked. You were just a false alarm case.~
T05-10 T One more thing for later. In machine learning books, the share of thieves you catch is called recall, and the share of blocked transfers that really were fraud is called precision. Same two ideas: catches, and false alarms. These are just the machine learning names for these ideas.~

= Let the Computer Learn the Points
T06-01 T See now, one problem. We made up those points ourselves. 3 for a new phone, 4 for a big amount. Real banks don't guess, actually.
R06-01 R Then who chooses the points?
T06-02 T The computer does. You show it thousands of past transfers, with the right answers for each one: honest or fraud. It tries some points, checks how many it gets wrong, and adjusts. Over and over.
R06-02 R Guess, check, adjust. Like my homework!
T06-03 T The model that does this is called logistic regression. Don't worry about the name. It learns a point for each clue, adds them up, and turns the total into a chance of fraud, from 0 to 100 percent.~
T06-04 T Here's the code. First we load our transfers: five clue columns, and one answer column. 1 for fraud, and 0 for honest.
T06-05 T We keep 30 percent aside as a test for the model. After the model has trained, we use it to check if the model is really learning. It tests the model on transfers it has not seen before.
T06-06 T Then one line trains it.
R06-FIT R Fit!
T06-07 T So here are the points the model learned. A new phone got 2.89 points. Late night got 1.84 points. Big amount got 3.19 points. New recipient got 2.51 points. Different state got 1.80.
R06-03 R Big amount is still the scariest! And new phone is second. Almost the same as our guess!
T06-08 T Yeah. Almost the same. But this time the computer found them from the data, not from guessing. Now, for any transfer, it gives a chance of fraud. Amaka's account?
R06-04 R Ninety-three percent chance of fraud.
T06-09 T And your rent?
R06-05 R About ten percent. Ten point five, to be exact.
T06-10 T Now the threshold comes back. By default, Python blocks anything at 50 percent or more. On our 1,500 test transfers, that caught only 15 out of 31 frauds in our test set.
R06-06 R Only fifteen? That's terrible!
T06-11 T Yeah, half the thieves escaped. Because fraud is rare, the model is rarely 50 percent sure. So we move the dial ourselves. One line: block anything at 10 percent or more. Now we catch 26 out of 31 in our test set, and 31 honest people were blocked.
R06-07 R Wait. Your rent was ten point five percent. So at ten percent... blocked again!
T06-12 T Yeah, blocked again. That's the price of catching more thieves.~

= So Why Was Your Transfer Blocked?
T07-01 T So, back to the question from the start. Why did your bank block your transfer?
R07-01 R Because it scored above the line! Big amount, new person...
T07-02 T Right. Real banks use hundreds of clues, not just five. But the idea is the same: clues become a score, the score meets a line, and the bank chooses that line knowing some honest people would get blocked.
T07-03 T So if it happens to you, don't panic. Just confirm from your bank app, or call your bank. You're just a false alarm. You're not a suspect.~
T07-04 T So, a few takeaways from this video. One: accuracy lies when the class you are trying to predict is very rare. Two: a model gives a score, and a threshold turns it into a decision. Three: every threshold trades false alarms for misses.
R07-02 R And four: never trust a model that trusts everybody.
T07-05 T And yes, of course, four. Now tell me in the comments: has your bank ever blocked your transfer? If yes, what were you trying to pay for?
T07-06 T In my next video, we'll build a fraud detector on a real dataset, with real fraud, and see if we can beat the lazy model.
R07-03 R Am I conscious yet?
T07-07 T Haha, not yet. See you in the next one. Bye.
"""
WHO = dict(T='TEACHER', R='MODEL')
def spoken(t):
    for a, b in SAY.items(): t = t.replace(a, b)
    return t
def rows(text, extra=.42):
    out, n = [], 0
    for raw in text.strip().split('\n'):
        raw = raw.strip()
        if not raw: continue
        if raw[0] == '=': n += 1; out.append(('ch%d' % n, 'CARD', raw[2:], None, 0)); continue
        i, w, t = raw.split(' ', 2); gap = extra if w == 'R' or i.startswith('T') else extra
        while t.endswith('~'): t = t[:-1]; gap += .6
        out.append((i, WHO[w], t, spoken(t) if spoken(t) != t else None, gap))
    return out
def lines(): return rows(TEXT)
