# Storyboard

Times are estimates. The real voices set the final timing.

## The lesson: Every Linear Regression Model Explained for Beginners

| Time | Who | Line |
|---|---|---|
| 0:00 | Robot | I can guess the rent of a flat I have never seen! |
| 0:05 | Teacher | Wonderful. How does it work? |
| 0:08 | Robot | No idea. I just press the button. |
| 0:12 | Teacher | Then today we open the box. You don't need any maths background. If you can add and multiply, you can follow all of this. |
| 0:22 | Narrator | You'll meet six models. Simple, multiple and polynomial regression learn a pattern. Ridge, Lasso and Elastic Net keep that pattern under control. Don't worry about the names. Each one is a small step from the one before. |
| 0:37 | CHAPTER | **A Line That Guesses** |
| 0:39 | Teacher | You're looking for a flat. So you ask three neighbours what they pay. One room, two hundred dollars. Two rooms, four hundred. Three rooms, five hundred. |
| 0:49 | Robot | But I want four rooms. Nobody here has four rooms! |
| 0:54 | Teacher | So you have to guess. Let's put the neighbours on a chart. Further right means more rooms. Higher up means more rent. |
| 1:03 | Robot | The dots climb, like stairs. |
| 1:06 | Teacher | Good eye. So draw one straight line through them, and keep going. Now read the line at four rooms. |
| 1:14 | Robot | About six hundred and seventy dollars! |
| 1:17 | Narrator | That is regression. The word sounds scary, but it only means this. Use the examples you have, to guess a number you don't have. |
| 1:27 | Teacher | Now, how do you describe a line to a computer? You only need two numbers. The first is the start. That's the height where the line begins, before you add any rooms. |
| 1:40 | Teacher | The second is the step. That's how much the rent goes up when you add one room. |
| 1:47 | Robot | So my guess is the start, plus one step for every room? |
| 1:53 | Teacher | Exactly. In our line, the start is sixty seven, and every step is one hundred and fifty. So what do you guess for four rooms? |
| 2:03 | Robot | Sixty seven to start. Then four steps of one hundred and fifty. Six hundred and sixty seven! The same as on the chart! |
| 2:12 | Narrator | In books, the step is called the weight, and the start is called the bias. Same things, fancier names. |
| 2:21 | CHAPTER | **How the Machine Learns** |
| 2:23 | Teacher | But where did those two numbers come from? Nobody gave them to the machine. So it does what you would do. It tries something, and checks how wrong it was. |
| 2:35 | Teacher | First try. Start at one hundred, with steps of one hundred. Now compare your guesses with the real rents. |
| 2:43 | Robot | One room. I guess two hundred. The real rent is two hundred. Perfect! |
| 2:48 | Robot | Two rooms. I guess three hundred, but it's really four hundred. I missed by one hundred. |
| 2:55 | Robot | Three rooms. I guess four hundred, but it's really five hundred. I missed by one hundred again. |
| 3:02 | Teacher | Add up your misses. |
| 3:05 | Robot | Two hundred. Is that bad? |
| 3:07 | Teacher | It's a score, like in golf. Lower is better. So let's beat it. Your guesses were too low, so take bigger steps. One hundred and fifty. |
| 3:18 | Robot | Now I guess two hundred and fifty, four hundred, and five hundred and fifty. I miss by fifty, zero, and fifty. |
| 3:27 | Teacher | So the total is? |
| 3:29 | Robot | One hundred! It was two hundred before. I'm getting better! |
| 3:33 | Teacher | You are. But look. Now the line is too high at both ends. So keep the steps, and lower the start, from one hundred to sixty seven. |
| 3:44 | Robot | I miss by seventeen, thirty three, and seventeen. That's sixty seven in total. My best score! |
| 3:52 | Teacher | One small detail. The machine multiplies each miss by itself before it adds them up. So a miss of two counts as four. But a miss of ten counts as one hundred. |
| 4:05 | Robot | So one big mistake is much worse than a few small ones. |
| 4:10 | Narrator | Right. And that's all learning is. Guess. Measure the miss. Change the numbers a little. Keep what helps. The machine repeats this until nothing helps any more. |
| 4:22 | Narrator | In Python, it's only a few lines. Here are the rooms. Here are the rents. Then we make a model, and tell it to fit. Fit means, go and learn. It prints the step, one hundred and fifty, and the start, about sixty seven. Then we ask about four rooms. |
| 4:42 | Robot | Six hundred and sixty seven dollars. For a flat nobody told me about! |
| 4:47 | Narrator | One clue, and one straight line. That's called simple linear regression. |
| 4:53 | CHAPTER | **Is It Any Good?** |
| 4:54 | Robot | My line misses by sixty seven dollars in total. Is that good? |
| 5:00 | Teacher | Compare it with somebody lazy. Somebody who never looks at the rooms. Whatever you ask, they say the average rent. |
| 5:08 | Robot | One room? Three hundred and sixty seven. A castle? Three hundred and sixty seven. |
| 5:14 | Narrator | The lazy guesser misses by three hundred and thirty three in total. Our line misses by sixty seven. So looking at the rooms removed most of the mistake. |
| 5:26 | Teacher | People turn this comparison into one score, called R squared. One means perfect. Zero means you're no better than the lazy guesser. Our line gets zero point nine six. |
| 5:37 | Robot | Almost one! That goes on my fridge. |
| 5:41 | Teacher | One warning. Always look at your data first. Imagine a fourth neighbour. Three rooms, but the rent is two thousand, because the taps are made of gold. |
| 5:52 | Robot | My line jumped! Now it thinks every big flat has gold taps! |
| 5:58 | Narrator | Remember, the machine hates one big miss more than many small ones. So it moves the whole line, just to please one strange flat. A point like that is called an outlier. If it's a typing mistake, fix it. If it's real, ask yourself if it belongs with the others. |
| 6:18 | CHAPTER | **More Than One Clue** |
| 6:20 | Robot | I have a problem. Two flats, both with four rooms. One costs seven hundred, and the other costs one thousand. My line can't explain that! |
| 6:30 | Teacher | Because rooms are not the only thing that matters. One flat is close to the city centre. The other is far away. |
| 6:39 | Teacher | So we give the machine two clues. The rooms, and the distance. And every clue gets its own price tag. |
| 6:48 | Narrator | Think of a restaurant bill. Every item has a price. You multiply the price by how many you had, and then you add it all up. This model does the same thing. |
| 7:01 | Teacher | Here's what the machine learned. Every flat starts at three hundred. Every room adds two hundred. And every kilometre from the centre takes away fifty. |
| 7:11 | Robot | Takes away? So the price tag is minus fifty? |
| 7:16 | Teacher | Yes. A minus only means this. More kilometres, less rent. Living far away is cheaper. |
| 7:22 | Teacher | Now you write the bill. Four rooms, and eight kilometres from the centre. |
| 7:28 | Robot | Four rooms, at two hundred each. Eight hundred. |
| 7:31 | Robot | Eight kilometres, at minus fifty each. Minus four hundred. |
| 7:36 | Robot | Three hundred, plus eight hundred, minus four hundred. Seven hundred dollars! |
| 7:40 | Teacher | And the other flat? Four rooms as well, but only two kilometres away. |
| 7:46 | Robot | This time I only lose one hundred. So it costs one thousand dollars. Mystery solved! |
| 7:53 | Narrator | This is multiple linear regression. Multiple just means more than one clue. Ten clues, ten price tags. And the machine finds them the same way as before. Guess, measure the miss, and adjust. |
| 8:07 | Teacher | Careful with one thing. A price tag tells you what happens when you change one clue, and keep the others the same. One more room, at the same distance, is two hundred more. |
| 8:21 | Narrator | In Python, one thing changes. Every flat now has two numbers, the rooms and the distance. The machine prints two price tags, and the start. And for four rooms at eight kilometres, it says seven hundred. |
| 8:36 | CHAPTER | **When a Line Can't Bend** |
| 8:37 | Teacher | Not everything climbs in a straight line. Robot, let's measure your focus, from zero to five. You've had no coffee yet. |
| 8:46 | Robot | One out of five. What is a word? |
| 8:50 | Teacher | Two cups. |
| 8:51 | Robot | Five out of five! I can see through time! |
| 8:55 | Teacher | And four cups? |
| 8:57 | Robot | One out of five. I can hear colours. Who is shaking the room? |
| 9:03 | Teacher | Let's put you on a chart. No coffee, one. One cup, four. Two cups, five. Three cups, four again. Four cups, back down to one. |
| 9:14 | Robot | It goes up, and then down. Like a hill. |
| 9:18 | Teacher | Now try to draw a straight line through a hill. |
| 9:22 | Robot | The best I can do is flat. It says coffee does nothing! |
| 9:28 | Teacher | The line isn't stupid. It just can't bend. So we need two forces. One that lifts you up, and one that pulls you back down later. |
| 9:38 | Teacher | The lift is easy. Every cup gives you four points. For the pull, here's the trick. Take the cups, and multiply them by themselves. One times one is one. Two times two is four. Three times three is nine. Four times four is sixteen. |
| 9:56 | Robot | It starts tiny, and then it gets huge! |
| 10:00 | Teacher | And that's exactly what we want from a pull. Weak at first, strong later. So your focus starts at one, we add the lift, and we take away the pull. |
| 10:12 | Robot | One cup. One, plus four, minus one. Four! |
| 10:16 | Robot | Two cups. One, plus eight, minus four. Five! |
| 10:20 | Robot | Three cups. One, plus twelve, minus nine. Four! |
| 10:24 | Robot | Four cups. One, plus sixteen, minus sixteen. Back to one. The coffee took back everything it gave me! |
| 10:32 | Narrator | So at first the lift wins, and the curve goes up. Later the pull wins, and the curve comes down. That's how you build a bend. |
| 10:43 | Narrator | This is called polynomial regression. It's a big name for a small trick. Take a clue you already have, multiply it by itself, and use the answer as an extra clue. |
| 10:56 | Narrator | In Python, polynomial features makes that extra clue for us. The two means, go up to cups times cups. After that, it's the same model as before. And for three cups, it says four. |
| 11:10 | CHAPTER | **Memorising Is Not Learning** |
| 11:12 | Robot | If one bend is good, then more bends must be better! Give me the bendiest curve you have! |
| 11:19 | Teacher | All right. Here are ten people. They told us how much coffee they had, and how focused they were. And here's your bendy curve. |
| 11:29 | Robot | It touches every single dot! Zero mistakes! I'm a genius! |
| 11:34 | Teacher | And here's the simple curve, with only one bend. |
| 11:38 | Robot | It misses nearly everybody by a little bit. Loser. |
| 11:43 | Teacher | Then let's ask both of them something new. Somebody drinks four cups. How focused are they? Remember, the scale goes from zero to five. |
| 11:52 | Robot | The simple curve says about one. And mine says... minus ten. |
| 11:57 | Teacher | Minus ten. Out of five. |
| 12:00 | Robot | I would like to be retrained, please. |
| 12:04 | Narrator | What went wrong? Picture two students before an exam. The first one understands the lesson. The second one memorises the answers from last year. On last year's questions, the second student is perfect. But then the questions change. |
| 12:19 | Robot | And the second student cries. |
| 12:22 | Narrator | Your bendy curve is the second student. It didn't learn how coffee works. It memorised ten people. This is called overfitting. |
| 12:31 | Teacher | So never judge a model on the examples it learned from. Hide some examples, and test it on those. Here are thirty new people. |
| 12:41 | Robot | On average, the simple curve misses by zero point four. The bendy one misses by one point four. That's more than three times worse! |
| 12:51 | Teacher | Perfect on the old questions. Terrible on the new ones. That's how you catch it. |
| 12:58 | CHAPTER | **Ridge: A Fee for Big Numbers** |
| 13:00 | Teacher | So how do we stop a curve from going wild? Let's look inside. These are the numbers each curve uses. |
| 13:08 | Robot | The simple curve uses about four, and minus one. Nice and small. |
| 13:13 | Robot | And mine uses one thousand five hundred! And minus one thousand three hundred! |
| 13:19 | Teacher | There's our clue. To swing up and down through every dot, a curve needs huge numbers. Wild curve, huge numbers. Calm curve, small numbers. |
| 13:29 | Robot | So let's ban huge numbers! |
| 13:31 | Teacher | Almost. We don't ban them. We make them expensive. |
| 13:36 | Teacher | It's like walking a dog on a stretchy leash. The dog is allowed to run. |
| 13:43 | Narrator | It can run towards the data. But the further it goes, the harder the leash pulls it back. |
| 13:50 | Robot | And the dog is the number? |
| 13:53 | Teacher | The dog is the number. Staying close to zero is almost free. A little stretch costs a little. But a long stretch costs a lot. And we decide how strong the leash is. |
| 14:07 | Teacher | So we change the score. Before, it was only the misses. Now it's the misses, plus a fee for big numbers. |
| 14:16 | Teacher | The fee is easy. Take each number, and multiply it by itself. What does the simple curve pay? |
| 14:23 | Robot | Four times four is sixteen. And one times one is one. So about seventeen. |
| 14:29 | Teacher | And the bendy curve? |
| 14:32 | Robot | More than five million! |
| 14:34 | Teacher | We don't need the whole fee. One hundredth of it is enough. So divide both fees by one hundred, and add the misses. Who wins now? |
| 14:45 | Robot | The simple curve pays zero point four. Mine pays fifty six thousand. I lose. I really, really lose. |
| 14:53 | Narrator | Look at what just happened. Before the fee, the bendy curve won, because it had zero misses. With the fee, the simple curve wins easily. The machine can still use a big number, but only if it's worth the price. This is Ridge regression. |
| 15:11 | Teacher | And that one hundredth is a knob you can turn. At zero, there's no fee, and the curve goes wild. Turn it up a little, and the curve calms down. Turn it up much too far, and every number gets squashed, until the curve is nearly flat. |
| 15:30 | Robot | Not too loose. Not too tight. |
| 15:33 | Narrator | In books, this knob is called lambda. In Python, it's called alpha. And in the code, Ridge is just one new word. We kept all nine bends. But now, for four cups, the answer is about zero point five, and not minus ten. |
| 15:50 | Robot | Tired and shaky. Finally, something I can believe! |
| 15:55 | CHAPTER | **Lasso: Throw Out the Junk** |
| 15:56 | Teacher | New problem. Here are ten clues about a flat. Rooms, distance and floor really matter. The other seven are junk. The owner's shoe size. A lucky number. The pigeons on the roof. |
| 16:09 | Robot | I counted those pigeons for three days. |
| 16:13 | Teacher | Let's see if the machine can tell. This is plain regression. Every bar is the price tag of one clue. Green clues matter. Red clues are junk. |
| 16:24 | Robot | It gave a price to everything! Even the pigeons! |
| 16:28 | Teacher | Now Ridge. It charges a fee for every price tag, and the fee is the number times itself. |
| 16:36 | Robot | Most bars got shorter. But the junk is still there. |
| 16:40 | Teacher | So we want a model that's brave enough to say, this clue is worth nothing. Throw it out. That's the Lasso. |
| 16:49 | Robot | Yee ha! Come here, lucky number! |
| 16:52 | Narrator | Lasso ropes in the clues that don't help, and pulls them down to zero. Not small. Exactly zero. They leave the model. |
| 17:02 | Robot | Goodbye, pigeons. |
| 17:04 | Robot | But why can Lasso throw things out, when Ridge can't? |
| 17:08 | Teacher | Because of the fee. Say the shoe size gets a tiny price tag. Zero point one. And say that, by pure luck, it helps a little. It saves us two cents of mistakes. |
| 17:21 | Teacher | What does Ridge charge? Remember, the number times itself. |
| 17:26 | Robot | Zero point one, times zero point one. That's only one cent! |
| 17:30 | Teacher | It saves two cents, and costs one. Do you keep it? |
| 17:35 | Robot | Sure, I make a profit. The shoe size stays. |
| 17:40 | Teacher | Now Lasso. Its fee is even simpler. It charges the number itself. Zero point one costs ten cents. |
| 17:47 | Robot | Save two cents, and pay ten? No way. The shoe size is out! |
| 17:53 | Narrator | That's the whole difference. For Ridge, a tiny number is almost free, so junk can hide. For Lasso, even a tiny number has to earn its place. If a clue doesn't help enough, its price tag becomes exactly zero. |
| 18:09 | Teacher | So here are our ten clues again, this time with Lasso. |
| 18:14 | Robot | Rooms, distance, floor. And seven zeros! It found the junk by itself! |
| 18:19 | Narrator | It also misses by less than plain regression on four hundred new flats. Real data is rarely this tidy. But a model with three clues is much easier to explain than a model with ten. |
| 18:34 | Narrator | In Python, we change one word again. Then we count the price tags that are not zero. Three. |
| 18:42 | CHAPTER | **Elastic Net: Both Fees** |
| 18:44 | Teacher | Lasso has one weakness. Twins. Imagine two clues that say almost the same thing. The size of a flat in square metres, and its size in square feet. |
| 18:55 | Robot | That's one clue, wearing two hats. |
| 18:58 | Teacher | Right. Together, they deserve a price tag of two. They could share it, one each. Or one twin could take it all. Let's see what Ridge charges. |
| 19:09 | Robot | If they share, one times one, plus one times one. Two. If one takes it all, two times two. Four! Sharing is cheaper! |
| 19:19 | Teacher | So with Ridge, the twins share. Now Lasso. It only adds the numbers. |
| 19:24 | Robot | If they share, one plus one. Two. If one takes it all, two. It's the same price! |
| 19:32 | Teacher | So Lasso doesn't care. It usually keeps one twin, and throws out the other. And if the data changes a little, it might throw out the other one instead. |
| 19:43 | Robot | That poor twin didn't do anything wrong! |
| 19:47 | Teacher | And that's the danger. You'd think that clue was useless. It was only unlucky. |
| 19:53 | Teacher | So let's charge both fees at once. The Lasso fee throws out the junk. The Ridge fee makes the twins share. And that's Elastic Net. |
| 20:04 | Narrator | Here's the real result. With Lasso, the twins get one point seven, and zero. With Elastic Net, they get zero point eight six each. Nobody is thrown out by accident. |
| 20:17 | Narrator | In Python, there are two knobs. Alpha says how big the fees are. And l one ratio is the mix. One is all Lasso. Zero is all Ridge. A half is half and half. |
| 20:30 | Robot | One fee to clean up. One fee to share. I like it. |
| 20:36 | CHAPTER | **Where Do You Set the Knob?** |
| 20:38 | Robot | Who decides how big the fee is? Can I pick seven? I like seven. |
| 20:44 | Teacher | Don't pick. Test. It's like a practice exam. Cut your examples into five piles. Learn from four of them, and check yourself on the fifth. |
| 20:54 | Teacher | Then swap, so another pile is the checker. Do it five times, until every pile had a turn. Then take the average miss. |
| 21:04 | Narrator | Do that for every setting of the knob, and keep the one with the smallest miss. Here are our ten clues, with Lasso. Too low, and the junk gets in. Too high, and it throws out good clues. The best setting here is zero point three. |
| 21:22 | Teacher | This is called cross validation. And there's one more habit to learn. Put all your clues on the same scale first. |
| 21:31 | Robot | Why? |
| 21:32 | Teacher | Because the fee only looks at the size of the price tag. Fifty dollars less per kilometre is the same as five cents less per metre. Same city, same rent, but a much smaller number. So the fee wouldn't be fair. |
| 21:48 | Narrator | Python can do both jobs. Standard scaler puts the clues on the same scale. LassoCV tries many knob settings, tests each one, and keeps the best. |
| 22:00 | CHAPTER | **Which One Do I Use?** |
| 22:02 | Teacher | Let's see what you remember. Try to answer before the robot does. One clue, and the dots look straight. |
| 22:10 | Robot | Simple regression! |
| 22:11 | Teacher | Several clues. |
| 22:13 | Robot | Multiple regression! |
| 22:14 | Teacher | The dots make a hill. |
| 22:17 | Robot | Polynomial! But not too many bends. I've learned. |
| 22:21 | Teacher | All the clues are useful, but the numbers are going wild. |
| 22:25 | Robot | Ridge! Charge them! |
| 22:27 | Teacher | Lots of clues, and you think most of them are junk. |
| 22:32 | Robot | Lasso. Yee ha. |
| 22:34 | Teacher | Lots of junk, and some twins. |
| 22:37 | Robot | Elastic Net! |
| 22:39 | CHAPTER | **The Whole Story** |
| 22:41 | Narrator | Here's everything on one board. Simple regression is one clue, and one line. Multiple gives every clue its own price tag. Polynomial multiplies a clue by itself, to make a bend. Ridge charges a fee for big numbers, to keep things calm. Lasso's fee throws out the junk. And Elastic Net uses both. |
| 23:02 | Teacher | And all six of them learn the same way. Guess. Measure the miss. Adjust. |
| 23:08 | Narrator | Now it's your turn. A flat starts at three hundred. Every room adds two hundred. Every kilometre takes away fifty. What's the rent for three rooms, four kilometres from the centre? Write your answer in the comments. |
| 23:23 | Robot | Am I conscious yet? |
| 23:25 | Teacher | You asked good questions today. That's close. |

## Short 1: How A Machine Guesses A Number It Has Never Seen

| Time | Who | Line |
|---|---|---|
| 0:00 | Robot | I can guess the rent of a flat I have never seen! |
| 0:05 | Teacher | With three dots, and one line. Watch. |
| 0:08 | Teacher | You're looking for a flat. So you ask three neighbours what they pay. One room, two hundred dollars. Two rooms, four hundred. Three rooms, five hundred. |
| 0:19 | Robot | But I want four rooms. Nobody here has four rooms! |
| 0:23 | Teacher | So you have to guess. Let's put the neighbours on a chart. Further right means more rooms. Higher up means more rent. |
| 0:32 | Robot | The dots climb, like stairs. |
| 0:35 | Teacher | Good eye. So draw one straight line through them, and keep going. Now read the line at four rooms. |
| 0:42 | Robot | About six hundred and seventy dollars! |
| 0:45 | Narrator | That is regression. The word sounds scary, but it only means this. Use the examples you have, to guess a number you don't have. |
| 0:55 | Teacher | Now, how do you describe a line to a computer? You only need two numbers. The first is the start. That's the height where the line begins, before you add any rooms. |
| 1:08 | Teacher | The second is the step. That's how much the rent goes up when you add one room. |
| 1:15 | Robot | So my guess is the start, plus one step for every room? |
| 1:20 | Teacher | Exactly. In our line, the start is sixty seven, and every step is one hundred and fifty. So what do you guess for four rooms? |
| 1:30 | Robot | Sixty seven to start. Then four steps of one hundred and fifty. Six hundred and sixty seven! The same as on the chart! |
| 1:40 | Narrator | In books, the step is called the weight, and the start is called the bias. Same things, fancier names. |
| 1:48 | Teacher | So remember. Examples in, line through them, guess out. That's regression. |
| 1:53 | Robot | And I thought it was magic. |
| 1:55 | Teacher | Next question. How does the machine find the best line? That's in the full lesson, on The Code Artist! |

## Short 2: How A Machine Learns From Its Mistakes

| Time | Who | Line |
|---|---|---|
| 0:00 | Robot | I was wrong by two hundred. Then by one hundred. Then by sixty seven. And nobody told me the answer! |
| 0:08 | Teacher | That is machine learning. Let's do it by hand. |
| 0:12 | Teacher | Here are three flats. One room costs two hundred. Two rooms, four hundred. Three rooms, five hundred. We want a line that guesses the rent. |
| 0:22 | Teacher | A line needs two numbers. A start, and a step for every room you add. But which start, and which step? |
| 0:31 | Teacher | Nobody tells the machine. So it does what you would do. It tries something, and checks how wrong it was. |
| 0:39 | Teacher | First try. Start at one hundred, with steps of one hundred. Now compare your guesses with the real rents. |
| 0:47 | Robot | One room. I guess two hundred. The real rent is two hundred. Perfect! |
| 0:52 | Robot | Two rooms. I guess three hundred, but it's really four hundred. I missed by one hundred. |
| 0:59 | Robot | Three rooms. I guess four hundred, but it's really five hundred. I missed by one hundred again. |
| 1:06 | Teacher | Add up your misses. |
| 1:08 | Robot | Two hundred. Is that bad? |
| 1:11 | Teacher | It's a score, like in golf. Lower is better. So let's beat it. Your guesses were too low, so take bigger steps. One hundred and fifty. |
| 1:21 | Robot | Now I guess two hundred and fifty, four hundred, and five hundred and fifty. I miss by fifty, zero, and fifty. |
| 1:30 | Teacher | So the total is? |
| 1:32 | Robot | One hundred! It was two hundred before. I'm getting better! |
| 1:36 | Teacher | You are. But look. Now the line is too high at both ends. So keep the steps, and lower the start, from one hundred to sixty seven. |
| 1:47 | Robot | I miss by seventeen, thirty three, and seventeen. That's sixty seven in total. My best score! |
| 1:54 | Narrator | Right. And that's all learning is. Guess. Measure the miss. Change the numbers a little. Keep what helps. The machine repeats this until nothing helps any more. |
| 2:05 | Robot | So learning is just being wrong, a little less each time. |
| 2:10 | Teacher | Exactly. For the Python code and the other models, watch the full lesson on The Code Artist! |

## Short 3: Why Two Flats With Four Rooms Cost Different Money

| Time | Who | Line |
|---|---|---|
| 0:00 | Robot | Two flats. Both have four rooms. One costs seven hundred, the other costs one thousand. Why? |
| 0:07 | Teacher | Because a price is really a bill. Let me show you. |
| 0:11 | Teacher | Because rooms are not the only thing that matters. One flat is close to the city centre. The other is far away. |
| 0:20 | Teacher | So we give the machine two clues. The rooms, and the distance. And every clue gets its own price tag. |
| 0:28 | Narrator | Think of a restaurant bill. Every item has a price. You multiply the price by how many you had, and then you add it all up. This model does the same thing. |
| 0:42 | Teacher | Here's what the machine learned. Every flat starts at three hundred. Every room adds two hundred. And every kilometre from the centre takes away fifty. |
| 0:52 | Robot | Takes away? So the price tag is minus fifty? |
| 0:56 | Teacher | Yes. A minus only means this. More kilometres, less rent. Living far away is cheaper. |
| 1:02 | Teacher | Now you write the bill. Four rooms, and eight kilometres from the centre. |
| 1:08 | Robot | Four rooms, at two hundred each. Eight hundred. |
| 1:11 | Robot | Eight kilometres, at minus fifty each. Minus four hundred. |
| 1:15 | Robot | Three hundred, plus eight hundred, minus four hundred. Seven hundred dollars! |
| 1:20 | Teacher | And the other flat? Four rooms as well, but only two kilometres away. |
| 1:25 | Robot | This time I only lose one hundred. So it costs one thousand dollars. Mystery solved! |
| 1:32 | Narrator | This is multiple linear regression. Multiple just means more than one clue. Ten clues, ten price tags. And the machine finds them the same way as before. Guess, measure the miss, and adjust. |
| 1:45 | Robot | So the A I is just a very fast waiter. |
| 1:49 | Teacher | For the Python code and the other models, watch the full lesson on The Code Artist! |

## Short 4: How To Teach A Straight Line To Bend

| Time | Who | Line |
|---|---|---|
| 0:00 | Robot | No coffee, I sleep. Two cups, I'm a genius. Four cups, I can hear colours! |
| 0:06 | Teacher | A straight line can't draw that. One small trick can. |
| 0:11 | Teacher | We'll score your focus from zero to five, and see how coffee changes it. |
| 0:16 | Teacher | Let's put you on a chart. No coffee, one. One cup, four. Two cups, five. Three cups, four again. Four cups, back down to one. |
| 0:27 | Robot | It goes up, and then down. Like a hill. |
| 0:31 | Teacher | Now try to draw a straight line through a hill. |
| 0:35 | Robot | The best I can do is flat. It says coffee does nothing! |
| 0:40 | Teacher | The line isn't stupid. It just can't bend. So we need two forces. One that lifts you up, and one that pulls you back down later. |
| 0:51 | Teacher | The lift is easy. Every cup gives you four points. For the pull, here's the trick. Take the cups, and multiply them by themselves. One times one is one. Two times two is four. Three times three is nine. Four times four is sixteen. |
| 1:08 | Robot | It starts tiny, and then it gets huge! |
| 1:12 | Teacher | And that's exactly what we want from a pull. Weak at first, strong later. So your focus starts at one, we add the lift, and we take away the pull. |
| 1:24 | Robot | One cup. One, plus four, minus one. Four! |
| 1:28 | Robot | Two cups. One, plus eight, minus four. Five! |
| 1:31 | Robot | Three cups. One, plus twelve, minus nine. Four! |
| 1:35 | Robot | Four cups. One, plus sixteen, minus sixteen. Back to one. The coffee took back everything it gave me! |
| 1:43 | Narrator | So at first the lift wins, and the curve goes up. Later the pull wins, and the curve comes down. That's how you build a bend. |
| 1:53 | Narrator | This is called polynomial regression. It's a big name for a small trick. Take a clue you already have, multiply it by itself, and use the answer as an extra clue. |
| 2:06 | Robot | So a big scary name, and it was just cups times cups. |
| 2:11 | Teacher | For the Python code and the other models, watch the full lesson on The Code Artist! |

## Short 5: The Perfect Model That Failed The Exam

| Time | Who | Line |
|---|---|---|
| 0:00 | Robot | Zero mistakes! My model is perfect! |
| 0:03 | Teacher | Then why did it just say minus ten, out of five? |
| 0:07 | Teacher | We want to guess how focused people are, from how many coffees they had. Focus goes from zero to five. |
| 0:16 | Teacher | All right. Here are ten people. They told us how much coffee they had, and how focused they were. And here's your bendy curve. |
| 0:25 | Robot | It touches every single dot! Zero mistakes! I'm a genius! |
| 0:30 | Teacher | And here's the simple curve, with only one bend. |
| 0:34 | Robot | It misses nearly everybody by a little bit. Loser. |
| 0:38 | Teacher | Then let's ask both of them something new. Somebody drinks four cups. How focused are they? |
| 0:45 | Robot | The simple curve says about one. And mine says... minus ten. |
| 0:49 | Teacher | Minus ten. Out of five. |
| 0:52 | Robot | I would like to be retrained, please. |
| 0:55 | Narrator | What went wrong? Picture two students before an exam. The first one understands the lesson. The second one memorises the answers from last year. On last year's questions, the second student is perfect. But then the questions change. |
| 1:11 | Robot | And the second student cries. |
| 1:13 | Narrator | Your bendy curve is the second student. It didn't learn how coffee works. It memorised ten people. This is called overfitting. |
| 1:22 | Teacher | So never judge a model on the examples it learned from. Hide some examples, and test it on those. Here are thirty new people. |
| 1:32 | Robot | On average, the simple curve misses by zero point four. The bendy one misses by one point four. That's more than three times worse! |
| 1:41 | Teacher | Perfect on the old questions. Terrible on the new ones. That's how you catch it. |
| 1:48 | Robot | Note to self. Understand. Don't memorise. |
| 1:51 | Teacher | And there's a way to cure it. Watch the full lesson on The Code Artist! |

## Short 6: One Small Fee Stops An AI Going Crazy

| Time | Who | Line |
|---|---|---|
| 0:00 | Robot | My model has zero mistakes, and it's still completely crazy! |
| 0:04 | Teacher | We can fix it with one small fee. |
| 0:08 | Teacher | Here are ten people. How many coffees they had, and how focused they were. The simple curve follows the pattern. The bendy curve chases every dot, and then falls off a cliff. |
| 0:21 | Teacher | So how do we stop a curve from going wild? Let's look inside. These are the numbers each curve uses. |
| 0:29 | Robot | The simple curve uses about four, and minus one. Nice and small. |
| 0:34 | Robot | And mine uses one thousand five hundred! And minus one thousand three hundred! |
| 0:40 | Teacher | There's our clue. To swing up and down through every dot, a curve needs huge numbers. Wild curve, huge numbers. Calm curve, small numbers. |
| 0:49 | Robot | So let's ban huge numbers! |
| 0:52 | Teacher | Almost. We don't ban them. We make them expensive. |
| 0:56 | Teacher | So we change the score. Before, it was only the misses. Now it's the misses, plus a fee for big numbers. |
| 1:05 | Teacher | The fee is easy. Take each number, and multiply it by itself. What does the simple curve pay? |
| 1:12 | Robot | Four times four is sixteen. And one times one is one. So about seventeen. |
| 1:18 | Teacher | And the bendy curve? |
| 1:20 | Robot | More than five million! |
| 1:22 | Teacher | We don't need the whole fee. One hundredth of it is enough. So divide both fees by one hundred, and add the misses. Who wins now? |
| 1:33 | Robot | The simple curve pays zero point four. Mine pays fifty six thousand. I lose. I really, really lose. |
| 1:40 | Narrator | Look at what just happened. Before the fee, the bendy curve won, because it had zero misses. With the fee, the simple curve wins easily. The machine can still use a big number, but only if it's worth the price. This is Ridge regression. |
| 1:58 | Robot | So big numbers aren't banned. They just have to be worth it. |
| 2:03 | Teacher | For the Python code and the other models, watch the full lesson on The Code Artist! |

## Short 7: How AI Throws Away Useless Information

| Time | Who | Line |
|---|---|---|
| 0:00 | Robot | I counted pigeons for three days, and the A I threw them away! |
| 0:05 | Teacher | Good. It just learned what doesn't matter. Here's how. |
| 0:09 | Teacher | We want to guess the rent of a flat. The machine gives every clue a price tag, which says how much that clue changes the rent. |
| 0:19 | Teacher | New problem. Here are ten clues about a flat. Rooms, distance and floor really matter. The other seven are junk. The owner's shoe size. A lucky number. The pigeons on the roof. |
| 0:32 | Teacher | Let's see if the machine can tell. This is plain regression. Every bar is the price tag of one clue. Green clues matter. Red clues are junk. |
| 0:43 | Robot | It gave a price to everything! Even the pigeons! |
| 0:47 | Teacher | We want a model that's brave enough to say, this clue is worth nothing. So we charge a fee for every price tag. There are two ways to do it. They're called Ridge and Lasso. |
| 1:01 | Teacher | Say the shoe size gets a tiny price tag. Zero point one. And say that, by pure luck, it helps a little. It saves us two cents of mistakes. |
| 1:13 | Teacher | Ridge charges the number times itself. So what does it cost? |
| 1:18 | Robot | Zero point one, times zero point one. That's only one cent! |
| 1:23 | Teacher | It saves two cents, and costs one. Do you keep it? |
| 1:27 | Robot | Sure, I make a profit. The shoe size stays. |
| 1:31 | Teacher | Now Lasso. It just charges the number itself. Zero point one costs ten cents. |
| 1:37 | Robot | Save two cents, and pay ten? No way. The shoe size is out! |
| 1:43 | Narrator | That's the whole difference. For Ridge, a tiny number is almost free, so junk can hide. For Lasso, even a tiny number has to earn its place. If a clue doesn't help enough, its price tag becomes exactly zero. |
| 1:59 | Teacher | So here are our ten clues again, this time with Lasso. |
| 2:03 | Robot | Rooms, distance, floor. And seven zeros! It found the junk by itself! |
| 2:09 | Robot | Goodbye, pigeons. |
| 2:10 | Teacher | For the Python code and the other models, watch the full lesson on The Code Artist! |

## Short 8: Why AI Sometimes Fires The Wrong Twin

| Time | Who | Line |
|---|---|---|
| 0:00 | Robot | Two clues. Equally good. The A I kept one, and fired the other! |
| 0:05 | Teacher | It wasn't personal. It was about the price. Let me show you. |
| 0:10 | Teacher | A model gives every clue a price tag, which says how much it matters. To keep the model simple, we charge a fee for each one. Ridge charges the number times itself. Lasso charges just the number. |
| 0:25 | Teacher | Now imagine twins. Two clues that say almost the same thing. The size of a flat in square metres, and its size in square feet. |
| 0:35 | Robot | That's one clue, wearing two hats. |
| 0:38 | Teacher | Right. Together, they deserve a price tag of two. They could share it, one each. Or one twin could take it all. Let's see what Ridge charges. |
| 0:49 | Robot | If they share, one times one, plus one times one. Two. If one takes it all, two times two. Four! Sharing is cheaper! |
| 0:58 | Teacher | So with Ridge, the twins share. Now Lasso. It only adds the numbers. |
| 1:04 | Robot | If they share, one plus one. Two. If one takes it all, two. It's the same price! |
| 1:11 | Teacher | So Lasso doesn't care. It usually keeps one twin, and throws out the other. And if the data changes a little, it might throw out the other one instead. |
| 1:22 | Robot | That poor twin didn't do anything wrong! |
| 1:26 | Teacher | And that's the danger. You'd think that clue was useless. It was only unlucky. |
| 1:32 | Teacher | So let's charge both fees at once. The Lasso fee throws out the junk. The Ridge fee makes the twins share. And that's Elastic Net. |
| 1:42 | Narrator | Here's the real result. With Lasso, the twins get one point seven, and zero. With Elastic Net, they get zero point eight six each. Nobody is thrown out by accident. |
| 1:54 | Robot | One fee to clean up. One fee to share. |
| 1:58 | Teacher | For the Python code and the other models, watch the full lesson on The Code Artist! |
