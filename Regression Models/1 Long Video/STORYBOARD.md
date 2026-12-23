# STORYBOARD - Every Linear Regression Model Explained

Estimated length 27 to 28 min. Times shift a little with the real voices (`python video.py chapters` prints the exact ones).

## 0:00  Cold open

| Time | Who | Says | On the board / in the scene |
|---|---|---|---|
| 0:00 | Robot | Ten people. Ten dots. And my curve touches every single one of them. Perfect score! | 10 dots out of 10 |
| 0:06 | Teacher | Beautiful. So how focused will someone be after four cups of coffee? | reaction shot |
| 0:11 | Robot | Minus ten. | 4 cups -> -10 |
| 0:13 | Teacher | Focus is scored from zero to five. | real scale: 0 to 5 |
| 0:16 | Robot | I would like to be retrained, please. | reaction shot |
| 0:20 | Narrator | That curve is a regression model, and it just made the most expensive mistake in machine learning. Today we meet the whole regression family. Simple, multiple and polynomial regression are the three that learn the pattern. Ridge, Lasso and Elastic Net are the three that stop this from happening. | learn the pattern; keep it calm |
| 0:39 | Narrator | We'll do every one of them by hand, with numbers small enough for paper. Then in Python. Keep a pen close. | by hand, then in Python |

## 0:48  One Feature, One Line

| Time | Who | Says | On the board / in the scene |
|---|---|---|---|
| 0:50 | Teacher | Start with the smallest model there is. Three flats. One room costs two hundred a month, two rooms cost four hundred, three rooms cost five hundred. What would you charge for a new one? | 1 room -> 200; 2 rooms -> 400; 3 rooms -> 500 |
| 1:03 | Robot | I would look at the other flats, and draw a line through them. | reaction shot |
| 1:09 | Teacher | That is the entire idea. Regression means predicting a number. Linear regression means predicting it with a line. | reaction shot |
| 1:16 | Narrator | The line has two numbers inside it. Prediction equals w times x, plus b. The weight, w, is the slope: how much the rent goes up for one more room. The bias, b, is where the line starts, when x is zero. | prediction = w x + b; w: up 1 room, how much?; b: where it starts |
| 1:33 | Robot | So learning means finding a good w and a good b. | reaction shot |
| 1:38 | Teacher | Exactly. Let's try a guess first. W equals one, and b equals one. What do you predict for our three flats? | guess: w = 1, b = 1 |
| 1:46 | Robot | One times one, plus one, is two. One times two, plus one, is three. One times three, plus one, is four. | predicted:  2   3   4 |
| 1:55 | Teacher | And the real rents are two, four and five. How far off are you? | real:  2   4   5 |
| 2:01 | Robot | Zero, one, and one. I'm always too low! | gaps:  0   1   1 |
| 2:05 | Narrator | Those gaps have a name. They are called residuals: the real value, minus the predicted value. Good line, short gaps. Bad line, long gaps. So we need one score that adds the gaps up. | board stays |
| 2:19 | Teacher | We can't simply add them, though. A gap of plus five and a gap of minus five would cancel, and a terrible line would score zero. | reaction shot |
| 2:29 | Robot | So make them all positive. Square them! | reaction shot |
| 2:32 | Teacher | Square them. Zero squared, one squared, one squared. Add those up, and divide by three flats. | 0^2 + 1^2 + 1^2 = 2 |
| 2:39 | Robot | Two, divided by three. Zero point six seven. Is that good? | 2 / 3 = 0.67 |
| 2:44 | Narrator | On its own, it means nothing. It's a score to compare lines with. It's called the mean squared error, and squaring does a second job: a gap twice as long hurts four times as much. The best line is the one with the lowest score. That method is called least squares. | mean squared error |

## 3:05  The Best Line, by Hand

| Time | Who | Says | On the board / in the scene |
|---|---|---|---|
| 3:06 | Teacher | Now the fun part. There's no need to guess a thousand lines. For one feature, we can calculate the best line directly. Step one: find the averages. | BEST w, BY HAND; rooms; rent |
| 3:17 | Robot | The average of one, two, three is two. The average of two, four, five is three point six seven. | avg 2; avg 3.67 |
| 3:25 | Teacher | Step two: how far is each flat from the average? In rooms first, and then in rent. | rooms - avg; rent - avg |
| 3:32 | Robot | Rooms: minus one, zero, plus one. Rent: minus one point six seven, plus zero point three three, plus one point three three. | reaction shot |
| 3:41 | Teacher | Step three: multiply each pair, and add them up. This asks, when rooms go up, does rent go up too? | multiply |
| 3:49 | Robot | Minus one times minus one point six seven is one point six seven. Zero. And one point three three. Together, three! | add: 3 |
| 3:58 | Teacher | Step four: square the room distances, and add those. This one only asks, how spread out are the rooms? | rooms squared |
| 4:06 | Robot | One, plus zero, plus one. Two. | add: 2 |
| 4:09 | Teacher | Last step. Divide. Three over two. | w = move together / spread |
| 4:11 | Robot | One point five! That's w? | reaction shot |
| 4:14 | Teacher | That's w. Every extra room adds one hundred and fifty to the rent. Now remember that little fraction, three over two. Ridge, Lasso and Elastic Net are all going to attack it, each in a different place. | 1 more room = +150; remember this fraction |
| 4:29 | Narrator | The bias is easier. The best line always passes through the average point. So b is the average rent, minus w times the average rooms. Three point six seven, minus three. Zero point six seven. | b = avg rent - w x avg rooms; b = 3.67 - 1.5 x 2; b = 0.67; rent = 1.5 x rooms + 0.67 |
| 4:43 | Narrator | And here's the same thing in Python. Create a linear regression, fit it, and print the weight and the bias. One point five, and zero point six seven. Scikit-learn just did what you did on paper. | board stays |
| 4:58 | Robot | I did it slower, but with feelings. | reaction shot |

## 5:02  How Good Is It?

| Time | Who | Says | On the board / in the scene |
|---|---|---|---|
| 5:04 | Teacher | A model without a grade is just an opinion. So let's grade the line. The most common grade is called R squared. | R^2 |
| 5:13 | Robot | Is that R, times R? | reaction shot |
| 5:15 | Teacher | It's a comparison. Imagine the laziest model in the world. Whatever you ask, it answers with the average rent. | lazy model: always 3.67 |
| 5:23 | Robot | How much for a castle? Three hundred and sixty seven. | reaction shot |
| 5:27 | Narrator | The lazy model's squared gaps add up to four point six seven. Our line's squared gaps add up to only zero point one seven. So we removed almost all of the mistake. | lazy mistake: 4.67; our mistake: 0.17 |
| 5:40 | Teacher | Do it properly, robot. One, minus our mistake over the lazy mistake. | 1 - ours / lazy |
| 5:45 | Robot | Zero point one seven, over four point six seven, is zero point zero four. One minus that. Zero point nine six! | 1 - 0.04 = 0.96 |
| 5:54 | Narrator | An R squared of one is perfect. Zero means you're no better than the average. And yes, it can go below zero, if your model is worse than being lazy. | 1 perfect, 0 lazy |
| 6:06 | Robot | Worse than lazy. That's almost a talent. | reaction shot |
| 6:09 | Teacher | One warning before we move on. Always plot the gaps. If they look like random dust, the line is fine. If they make a shape, like a smile, the truth is curved, and a straight line is the wrong tool. Keep that smile in mind. | ALWAYS PLOT THE GAPS |
| 6:27 | Robot | What if one flat is just weird? | reaction shot |
| 6:30 | Teacher | Great question. Let's add a palace: three rooms, but the rent is two thousand, because it has gold taps. Watch the line. | a palace: 2000 |
| 6:39 | Robot | It jumped up! One flat dragged the whole line! | reaction shot |
| 6:43 | Narrator | The weight went from one point five to five point five. Because gaps are squared, one huge gap shouts louder than all the polite ones together. Points like this are called outliers. So look at your data before you fit it. Is it a typing mistake, or a real palace? If it's a typing mistake, fix it. If it's real, ask whether palaces belong in your question at all. | w: 1.5 -> 5.5; OUTLIER; typo? fix it; real? think first |
| 7:10 | Robot | No palaces in my spreadsheet. Understood. | reaction shot |

## 7:14  Many Clues at Once

| Time | Who | Says | On the board / in the scene |
|---|---|---|---|
| 7:15 | Teacher | Rent doesn't only depend on rooms. Distance from the centre matters too. So now we have two features. This is multiple linear regression. | MULTIPLE REGRESSION |
| 7:25 | Robot | Multiple lines? | reaction shot |
| 7:26 | Teacher | Multiple features. Still one model. Every feature gets its own weight. | reaction shot |
| 7:31 | Narrator | The formula just grows. Weight one times rooms, plus weight two times distance, plus the bias. Ten features means ten weights. A thousand features, a thousand weights. Nothing else changes. | rent = w1 x rooms; + w2 x distance; + b |
| 7:43 | Teacher | Our four flats give a weight of two for rooms, minus zero point five for distance, and a bias of three. What does that minus tell you? | w1 = 2; w2 = -0.5; b = 3 |
| 7:54 | Robot | Further away is cheaper! Every extra kilometre takes fifty off the rent. | 1 km further = -50 |
| 7:59 | Teacher | Now predict. Four rooms, eight kilometres out. | reaction shot |
| 8:02 | Robot | Two times four is eight. Minus zero point five times eight is minus four. Plus three. Seven! Seven hundred a month. | 2 x 4 = 8; -0.5 x 8 = -4; + 3; = 7 |
| 8:11 | Narrator | Multiply the matching pairs, and add. That's a dot product, and it's the same move that runs inside every neural network. But what does this model look like? With one feature it was a line. With two, let's step inside. | DOT PRODUCT |
| 8:27 | Narrator | It's a flat sheet. Left to right is rooms. Near to far is distance. Height is rent. Walk right, and the sheet climbs. Walk away from the centre, and it sinks. | [falls through the board] INSIDE THE BOARD: 3D price sheet, robot walks on it |
| 8:40 | Robot | I'm standing on a prediction! | INSIDE THE BOARD: 3D price sheet, robot walks on it |
| 8:42 | Narrator | Each ball is a real flat. Training means tilting this sheet until the balls sit as close to it as possible. With three features or more nobody can draw it, but the arithmetic stays exactly the same. | INSIDE THE BOARD: 3D price sheet, robot walks on it |
| 8:57 | Teacher | Here's the sentence people get wrong in interviews. The weight for rooms is the effect of one more room, while everything else stays the same. | [world shrinks back onto the board] one more room,; everything else the same |
| 9:07 | Robot | So same distance, one more room, plus two hundred. | +200 |
| 9:11 | Teacher | Perfect. And never compare raw weights to decide what matters most. If distance was measured in metres, its weight would be a thousand times smaller, and nothing about the city would have changed. | do not compare raw weights:; km or metres changes them |
| 9:25 | Robot | So more clues is always better? | reaction shot |
| 9:28 | Teacher | Careful. On the training data, R squared never goes down when you add a clue. Even a useless one. Give the model your shoe size, and it'll find some tiny excuse to use it. | training: always up; even for junk clues |
| 9:41 | Robot | So a higher score might just mean more excuses. | reaction shot |
| 9:45 | Teacher | Exactly. That's why we always grade on data the model hasn't seen. You'll see how badly that can go in a few minutes. | new data: the truth; (sketch of the idea) |
| 9:55 | Narrator | In code, only the table changes. Two columns instead of one. The output shows both weights and the bias: two, minus zero point five, and three. | board stays |

## 10:06  When the Truth Bends

| Time | Who | Says | On the board / in the scene |
|---|---|---|---|
| 10:07 | Teacher | Not everything in life is a straight line. Robot, we're going to measure your focus. Start with no coffee. | CAFE: robot drinks, focus meter moves |
| 10:15 | Robot | Focus, one out of five. What is a word? | CAFE: robot drinks, focus meter moves |
| 10:19 | Teacher | Two cups. | CAFE: robot drinks, focus meter moves |
| 10:20 | Robot | Five out of five! I can see through time! | CAFE: robot drinks, focus meter moves |
| 10:24 | Teacher | And four cups? | CAFE: robot drinks, focus meter moves |
| 10:26 | Robot | One out of five. I can hear colours. Who is shaking the room? | CAFE: robot drinks, focus meter moves |
| 10:32 | Narrator | No coffee, one. Then four, five, four, and back to one. It goes up, and it comes down. Now fit the best straight line through that. | [whip pan]  |
| 10:43 | Robot | It's flat! The slope is zero! So coffee does nothing? | slope = 0 |
| 10:47 | Teacher | That's what the line says, and its R squared is exactly zero. The line isn't broken. It's just the wrong shape. So we give it one more feature, and we make that feature ourselves. Take the cups, and square them. | R^2 = 0; new column: cups^2 |
| 11:03 | Robot | Zero, one, four, nine, sixteen. | 0  1  4  9  16 |
| 11:05 | Teacher | Now it's multiple regression, with two columns: cups, and cups squared. The best weights are four, and minus one, with a bias of one. Test it on three cups. | 1 + 4 x cups - cups^2 |
| 11:17 | Robot | One, plus four times three, is thirteen. Minus nine. Four! That's the real score! | 1 + 12 - 9 = 4 |
| 11:23 | Narrator | That's polynomial regression. Degree two bends once. Degree three can bend twice. And here's the part that surprises people. This curve is still called linear regression. | board stays |
| 11:33 | Robot | That is clearly not a line. | reaction shot |
| 11:36 | Teacher | Linear describes the weights, not the picture. We only multiply weights by columns, and add. The columns are curvy. The recipe is not. | linear = in the weights |
| 11:46 | Narrator | In Python, polynomial features builds the extra columns, and the same linear regression does the rest. Put both in a pipeline, so they always travel together. | board stays |

## 11:57  The Curve That Knew Too Much

| Time | Who | Says | On the board / in the scene |
|---|---|---|---|
| 11:58 | Robot | If degree two is good, degree nine must be amazing! | reaction shot |
| 12:03 | Teacher | Let's try it. Real people are noisy, so here are ten of them. Degree one, the straight line, misses badly. That's underfitting. Degree two catches the shape. And degree nine? | degree 1: underfits; degree 2: good |
| 12:15 | Robot | It touches every dot! Zero mistakes! I'm a genius! | degree 9: 10 / 10 |
| 12:19 | Narrator | Ten dots, and ten numbers to play with, so of course it can touch them all. It didn't learn about coffee. It memorised ten people, including their bad mood that morning. That's overfitting. | OVERFITTING |
| 12:32 | Teacher | So we bring thirty new people it has never seen. On those, degree two is off by about half a point. Degree nine is off by two point four. | 30 new people; degree 2 is off by 0.45; degree 9 is off by 2.4 |
| 12:44 | Robot | Five times worse. That's where the minus ten came from! | reaction shot |
| 12:48 | Narrator | Watch both mistakes as the degree goes up. On the practice people, the mistake only falls. On the new people it drops, stays low, and then explodes. Never trust the yellow line alone. | practice people; new people; stop here: degree 2 |
| 13:01 | Teacher | Now let me show you a secret. Look inside the degree nine model. Look at its weights. | the weights of degree 9 |
| 13:08 | Robot | Minus one hundred and twenty six. Six hundred and twenty seven. Minus one thousand, three hundred and twenty. Plus one thousand, five hundred and one! | biggest: 1,501 |
| 13:19 | Teacher | The good model used four, and minus one. The wild one uses fifteen hundred. To squeeze through every dot, it needs giant weights pushing against each other. | good model: 4 and -1 |
| 13:29 | Narrator | This is the clue that unlocks the second half of the family. Wild models have huge weights. So what if big weights cost money? | wild model = huge weights |

## 13:40  The Twins

| Time | Who | Says | On the board / in the scene |
|---|---|---|---|
| 13:41 | Teacher | Before the cure, one more disease. This one hides in ordinary tables. Here's a flat's size in square metres. And here's the same size, in square feet. | reaction shot |
| 13:52 | Robot | That's the same clue twice. | same clue, twice |
| 13:55 | Teacher | Almost. Each was measured slightly roughly, so they're not perfect copies. We call features like this correlated. And they make plain regression panic. | CORRELATED: 0.9998; plain regression panics |
| 14:04 | Narrator | Here's why. If the true effect is about two, the model could use one plus one. Or ten, minus eight. Or minus four, plus six. The predictions come out nearly the same, so it can't decide. And a tiny change in the data throws it from one answer to another. | true effect: about 2; 1 + 1; 10 - 8; -4 + 6 |
| 14:24 | Robot | Minus four and six! Now seven and minus five! Make it stop! | reaction shot |
| 14:29 | Teacher | The predictions are fine. The weights are nonsense. If a doctor or a bank read those weights to understand the world, they'd believe that bigger flats are cheaper. | predictions ok,  weights nonsense |
| 14:40 | Narrator | So two different problems, curves that wiggle and weights that panic, have the same symptom. Weights that are far too big. Time for the medicine. It's called regularisation. | curves that wiggle; weights that panic; same symptom: weights far too big; REGULARISATION |

## 14:52  Ridge: the Leash

| Time | Who | Says | On the board / in the scene |
|---|---|---|---|
| 14:54 | Teacher | Ridge regression keeps the old goal: make the mistakes small. Then it adds a second goal: keep the weights small as well. | PARK: the weight is a dog on a stretchy leash |
| 15:03 | Narrator | Think of a dog on a stretchy leash. It can still run towards the data. But the further it goes from zero, the harder the leash pulls back. | PARK: the weight is a dog on a stretchy leash |
| 15:14 | Robot | And the weight is the dog? | PARK: the weight is a dog on a stretchy leash |
| 15:17 | Teacher | The weight is the dog. A little stretch is nearly free. A long stretch is very expensive, because Ridge charges for the weight squared. And lambda is how strong the leash is. | PARK: the weight is a dog on a stretchy leash |
| 15:30 | Teacher | On the board. The new score is the squared mistakes, plus lambda times the squared weights. We choose lambda. The model doesn't. | [park becomes a picture on the board] score = mistakes^2  +  lambda x w^2; we choose lambda |
| 15:39 | Robot | And what does that do to my fraction? Three over two? | reaction shot |
| 15:44 | Teacher | Ridge adds lambda to the bottom. That's all. Three, over two plus lambda. Try lambda equals one. | Ridge adds to the BOTTOM |
| 15:51 | Robot | Three over three. One! It was one point five, and now it's one. | reaction shot |
| 15:57 | Teacher | Lambda equals four? | reaction shot |
| 15:58 | Robot | Three over six. Zero point five. | reaction shot |
| 16:01 | Teacher | And lambda equals one thousand? | reaction shot |
| 16:04 | Robot | Three over one thousand and two. Zero point zero zero three. Tiny! But it's not zero. | reaction shot |
| 16:10 | Narrator | That's the signature of Ridge. It shrinks every weight, and it never quite reaches zero, because you can divide three by anything you like and something is always left. | shrinks every weight; never exactly 0 |
| 16:22 | Teacher | Now the twins. Same noisy data, same small changes, with Ridge switched on. | the twins, with Ridge |
| 16:27 | Robot | One and one. One and one. One and one. They're sharing! | 1 and 1: they share |
| 16:32 | Narrator | Splitting two into one plus one costs one squared plus one squared: two. Using minus four and six costs fifty two. So sharing is by far the cheapest way. And look at our degree nine monster with a little Ridge. The mistake on new people falls from two point four, to about a half. | 1^2 + 1^2 = 2; 4^2 + 6^2 = 52; off by 2.4 -> 0.5 |
| 16:54 | Robot | You put my monster on a leash! | reaction shot |
| 16:57 | Teacher | There's a price, and it's worth saying out loud. With the leash on, the model fits the practice people slightly worse. We accept a small mistake on purpose, and in return it stays calm on people it has never met. | practice: a bit worse; new people: much better |
| 17:13 | Robot | A little bit wrong, but reliable. Like my uncle's clock. | reaction shot |
| 17:17 | Narrator | In code, you change one word. Linear regression becomes Ridge. Scikit-learn calls lambda alpha, because lambda is already a word in Python. Alpha equals one gives our weight of one. | board stays |

## 17:30  Lasso: the Rope

| Time | Who | Says | On the board / in the scene |
|---|---|---|---|
| 17:32 | Teacher | Ridge keeps every feature, even the useless ones. Suppose we have ten clues about a flat. Rooms, distance and floor matter. The other seven are junk: the owner's shoe size, a lucky number, the pigeons on the roof. | ten clues about a flat |
| 17:47 | Robot | I counted those pigeons for three days. | reaction shot |
| 17:50 | Teacher | And they're worth nothing. We want a model brave enough to say so. Meet the Lasso. | worth = 0 |
| 17:58 | Robot | Yee ha! Come here, lucky number! | [push] PRAIRIE: cowboy robot ropes junk down to zero |
| 18:00 | Narrator | Lasso ropes in the weights that aren't earning their place, and pulls them down to exactly zero. Not small. Zero. The feature leaves the model. | PRAIRIE: cowboy robot ropes junk down to zero |
| 18:11 | Robot | Goodbye, pigeons. | PRAIRIE: cowboy robot ropes junk down to zero |
| 18:12 | Teacher | Here's how. Ridge charged for the weight squared. Lasso charges for the plain size of the weight. Minus three costs three. Plus three costs three. | [picture is torn] -3 costs 3,  +3 costs 3 |
| 18:23 | Robot | Such a small change! | reaction shot |
| 18:25 | Teacher | With a big result. On our fraction, Lasso doesn't touch the bottom. It takes lambda away from the top. Three minus lambda, over two. Lambda equals one? | Lasso takes from the TOP; (charging half the squared mistakes) |
| 18:36 | Robot | Two over two. One. | reaction shot |
| 18:38 | Teacher | Same as Ridge, so far. Lambda equals two? | reaction shot |
| 18:41 | Robot | One over two. Zero point five. | reaction shot |
| 18:44 | Teacher | And three? | reaction shot |
| 18:45 | Robot | Three minus three is zero. Zero over two. Zero! It's gone! | reaction shot |
| 18:50 | Teacher | And if lambda is bigger than the top, it stays at zero. It doesn't go negative. The feature is simply out. | then it stays at 0 |
| 18:59 | Narrator | Dividing never gets you to zero. Subtracting does. If you remember one line from this video, make it that one. | dividing: never 0; subtracting: 0 |
| 19:08 | Teacher | Now the ten clues. Twenty four flats, and we invented the data, so we know that only the first three are real. Here's plain regression. | PLAIN |
| 19:18 | Robot | It gave a weight to everything! It thinks the weekday is worth half a point! | weekday: 0.5 ?! |
| 19:24 | Teacher | And Lasso? | LASSO |
| 19:25 | Robot | Rooms, distance, floor. And seven perfect zeros! | 7 perfect zeros |
| 19:29 | Narrator | It found the three real clues by itself. And on four hundred new flats, it makes smaller mistakes than plain regression: one point seven, against two point zero. With real data it's rarely this tidy, but this is why people love it. It predicts, and it tidies up. | on 400 new flats:  plain 2.0   Lasso 1.7 |
| 19:48 | Teacher | And watch what happens when we turn lambda up slowly, from left to right. Each line is one weight. | reaction shot |
| 19:55 | Narrator | The junk drops out first. Then the floor goes. Then the distance. The last one standing is rooms, the strongest clue of all. So Lasso also gives you a ranking: who survives the longest. | junk: out first; then floor; then distance; rooms: last |
| 20:09 | Robot | It's a talent show, for columns. | reaction shot |
| 20:12 | Narrator | In code, change the word again. Then count the weights that aren't zero. | board stays |

## 20:18  Why the Corner Wins

| Time | Who | Says | On the board / in the scene |
|---|---|---|---|
| 20:19 | Teacher | I want you to see why it happens, because this picture is in every textbook, and almost nobody explains it. Two weights. W one goes across. W two goes up. | two weights, one map |
| 20:32 | Narrator | This point is what plain regression wants. Every circle around it is a little worse than the one before. Now we add a budget. The weights must stay inside a shape around zero. | what plain regression wants |
| 20:45 | Teacher | For Ridge, the shape is a round circle. Grow the rings until they touch it. Where do they meet? | Ridge: a circle |
| 20:53 | Robot | On the side. One point one across, and zero point four up. Both weights are still alive. | touch: 1.1 and 0.4 |
| 21:00 | Teacher | For Lasso, the shape is a diamond, with sharp corners sitting right on the axes. Grow the rings again. | Lasso: a diamond |
| 21:08 | Robot | They hit the corner! And at the corner, w two is zero! | touch: 1.2 and 0 |
| 21:13 | Narrator | Round things get touched anywhere. Pointy things get touched on the point. And on those points, a weight is exactly zero. That's the whole secret of the Lasso. | corners make zeros |

## 21:25  Elastic Net: Both

| Time | Who | Says | On the board / in the scene |
|---|---|---|---|
| 21:26 | Teacher | So is Lasso always the best? Give it the twins. | Lasso meets the twins |
| 21:30 | Narrator | Two nearly identical features. One rope. Lasso keeps the first one, and throws the other away. Change the data a little, and it may pick the other. If both matter to you, that's a problem. | keeps one; drops the other |
| 21:44 | Robot | You can't just drop a twin! | reaction shot |
| 21:47 | Teacher | So we combine them. A rope to remove the junk, and a leash to keep the twins together. That's the Elastic Net. | rope: remove junk; leash: keep twins; ELASTIC NET |
| 21:57 | Teacher | By hand. Lasso takes from the top. Ridge adds to the bottom. Elastic Net does both. Use one for each. | rope on top; leash below |
| 22:05 | Robot | Three minus one is two. Two plus one is three. Two over three. Zero point six seven! | reaction shot |
| 22:12 | Narrator | Three minus lambda one, over two plus lambda two. You just calculated an Elastic Net by hand. And all three models are living inside one fraction. Set lambda two to zero, and it's Lasso. Set lambda one to zero, and it's Ridge. Set both to zero, and it's plain regression. | L2 = 0 -> Lasso; L1 = 0 -> Ridge; both 0 -> plain |
| 22:32 | Robot | It was one model all along. Wearing hats! | one model, different hats |
| 22:36 | Teacher | And here are the twins again. Lasso gave one point seven, and zero. Elastic Net gives zero point eight six, and zero point eight six. | Lasso: 1.7 and 0; Elastic Net: 0.86 and 0.86 |
| 22:46 | Narrator | In scikit-learn there are two dials. Alpha is the total strength. The L one ratio is the mix. One is pure Lasso, zero is pure Ridge, and zero point five is half and half. | board stays |

## 23:01  Choosing Lambda

| Time | Who | Says | On the board / in the scene |
|---|---|---|---|
| 23:02 | Robot | But who picks lambda? Can I pick seven? I like seven. | reaction shot |
| 23:07 | Teacher | Let's see what it does first. Lambda at zero: no leash, so the model can go wild. Lambda enormous: every weight is crushed, and we're back to the lazy model. The good one is somewhere in between. | zero: wild; huge: lazy; somewhere here |
| 23:22 | Narrator | So we test. Cut the training data into five pieces. Train on four of them, and check on the fifth. Then rotate, until every piece has been the checker once. Average the five mistakes. That's called K fold cross validation. | average the 5; K-FOLD; cross validation |
| 23:38 | Teacher | Do that for each lambda, and keep the winner. Read me the results, robot. | reaction shot |
| 23:44 | Robot | Zero point zero one: one point eight eight. Zero point one: one point five nine. Zero point three: one point four nine. One: two point two three. It goes down, then up! | 0.01 -> 1.88; 0.1 -> 1.59; 0.3 -> 1.49; 1 -> 2.23 |
| 23:56 | Teacher | The bottom of the valley is zero point three. So that's our lambda. And we never touched the final test data. | lambda = 0.3 |
| 24:05 | Narrator | Two rules, before you use any of these. Rule one: scale your features first. The penalty looks only at the size of a weight, and the size depends on the units. Metres or kilometres, it must be a fair fight. A standard scaler fixes that. | RULE 1: scale the features; km or metres must not matter |
| 24:23 | Narrator | Rule two: never punish the bias. It isn't a clue. It's only the starting height. Scikit-learn already leaves it alone. | RULE 2: never punish b; b is only the starting height |
| 24:32 | Robot | Scale first. Leave b alone. Got it. | reaction shot |
| 24:35 | Narrator | And here's the version to use at work. A pipeline with the scaler and LassoCV. It tries many lambdas, cross validates each one, and keeps the best. Three lines. | board stays |

## 24:48  Which One Do I Use?

| Time | Who | Says | On the board / in the scene |
|---|---|---|---|
| 24:50 | Teacher | Final exam. I describe a problem, and you choose the model. One clue, and the dots look straight. | reaction shot |
| 24:57 | Robot | Simple regression! | reaction shot |
| 24:58 | Teacher | Many clues, plenty of rows, and nothing strange. | reaction shot |
| 25:02 | Robot | Multiple regression! | reaction shot |
| 25:03 | Teacher | The gaps make a smile. | reaction shot |
| 25:06 | Robot | Polynomial! But low degree. I've learned. | reaction shot |
| 25:09 | Teacher | Many clues, they overlap, and you believe they all matter a little. | reaction shot |
| 25:14 | Robot | Ridge! | reaction shot |
| 25:15 | Teacher | Two hundred clues, and you suspect most of them are junk. | reaction shot |
| 25:19 | Robot | Lasso. Yee ha. | reaction shot |
| 25:21 | Teacher | Junk, and twins. | reaction shot |
| 25:23 | Robot | Elastic Net! | reaction shot |
| 25:25 | Narrator | These six aren't the only regression models. A decision tree can predict numbers too, and its prediction looks like a staircase. Nearest neighbours averages the closest people. Forests and neural networks go further still. But start with this family. It's fast, and it shows you its reasons. | tree: a staircase; neighbours: an average; forests, neural networks; start simple |
| 25:43 | Teacher | And one name to watch out for. Logistic regression. It has regression in the name, but people use it to choose between groups. Yes or no. Spam or not. | LOGISTIC REGRESSION; picks a group, not a number; spam / not spam |
| 25:55 | Robot | Who names these things? | reaction shot |
| 25:57 | Teacher | Not me. | reaction shot |

## 25:59  One Fraction

| Time | Who | Says | On the board / in the scene |
|---|---|---|---|
| 26:00 | Narrator | Let's put it all on one board. Plain regression: three over two. Ridge: make the bottom bigger. Lasso: take from the top. Elastic Net: do both. Simple, multiple and polynomial only decide which columns you feed in. | simple, multiple, polynomial = which columns go in |
| 26:15 | Teacher | So you can mix them. Polynomial features with Ridge on top is one of the best small models you'll ever build. | reaction shot |
| 26:24 | Narrator | And that brings us back to the start. The same ten people. The same degree nine. This time, with a leash. | degree 9 again; + Ridge |
| 26:32 | Teacher | So, robot. Four cups of coffee. How focused? | reaction shot |
| 26:36 | Robot | About zero point five, out of five. Tired. Shaky. But realistic! | 4 cups -> 0.5 |
| 26:41 | Teacher | That's an answer I can believe. | reaction shot |
| 26:44 | Narrator | Now it's your turn. Take the three flats, and work out Ridge with lambda equal to two. Put your answer in the comments. And tell us: if you could only keep one, would it be the leash, or the rope? | YOUR TURN; answer in the comments; A: the leash; B: the rope; keep only one: |
| 27:00 | Robot | Am I conscious yet? | reaction shot |
| 27:02 | Teacher | You learned when to hold back. That's close. | reaction shot |
