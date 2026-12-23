# STORYBOARD - six regression shorts

## Short 1: Three Divided by Two Is Machine Learning  (about 81 s)

Hook: 3 / 2 / = MACHINE LEARNING  ->  DO IT BY HAND

| Time | Who | Says | Board |
|---|---|---|---|
| 0 s | Robot | Three divided by two. That's machine learning. I'm serious! | picture / reaction |
| 4 s | Teacher | He's right. Watch a machine learn rent prices, with sums you did in school. | picture / reaction |
| 10 s | Narrator | Three flats. One room costs two hundred, two rooms four hundred, three rooms five hundred. We want the best line through the dots. | picture / reaction |
| 19 s | Teacher | First, the averages. Two rooms, and three point six seven in rent. Now, how far is each flat from the average? | rooms; rent; avg 2; avg 3.67; distance |
| 28 s | Robot | Rooms: minus one, zero, plus one. Rent: minus one point six seven, plus zero point three three, plus one point three three. | picture / reaction |
| 37 s | Teacher | Multiply each pair, and add them up. | multiply |
| 40 s | Robot | Three! | add: 3 |
| 41 s | Teacher | Now square the room distances, and add those. | square |
| 44 s | Robot | One, zero, one. Two! | add: 2 |
| 46 s | Teacher | Divide them. | DIVIDE |
| 48 s | Robot | Three over two. One point five! | picture / reaction |
| 50 s | Narrator | That's the weight. Every extra room adds one hundred and fifty to the rent. And the line has to pass through the average, so it starts at zero point six seven. | 1 more room = +150; rent = 1.5 x rooms + 0.67 |
| 63 s | Narrator | This is the same answer Python gives. Fit, print, one point five. | picture / reaction |
| 68 s | Teacher | So the famous machine learning was two sums and a division. | two sums + one division; = LINEAR REGRESSION |
| 72 s | Robot | I feel less mysterious now. | picture / reaction |
| 75 s | Teacher | Follow for more, and watch the full lesson on The Code Artist! | picture / reaction |

## Short 2: This AI Prices a Flat in One Line of Maths  (about 82 s)

Hook: 700 A MONTH / never saw the flat  ->  2 MULTIPLICATIONS

| Time | Who | Says | Board |
|---|---|---|---|
| 0 s | Robot | Four rooms, eight kilometres out. Seven hundred a month. I never saw the flat! | picture / reaction |
| 6 s | Teacher | And he used two multiplications. Here's the trick. | picture / reaction |
| 10 s | Narrator | Rent depends on more than rooms. Distance from the centre matters too. So the model takes two clues, and gives each one a weight. | picture / reaction |
| 19 s | Teacher | From four real examples, it learned these. Two for rooms. Minus zero point five for distance. And a starting price of three. | rooms: 2; km: -0.5; + 3 |
| 28 s | Robot | Why is one of them negative? | picture / reaction |
| 31 s | Teacher | You tell me. What happens to rent when you move further out? | picture / reaction |
| 36 s | Robot | It drops! Every extra kilometre takes fifty off. | picture / reaction |
| 40 s | Teacher | Now price it. Four rooms, eight kilometres. | picture / reaction |
| 43 s | Robot | Two times four is eight. Minus zero point five times eight is minus four. Plus three. Seven! | 2 x 4 = 8; -0.5 x 8 = -4; + 3; = 7   (700 a month) |
| 50 s | Narrator | Multiply the matching pairs, then add. That's called a dot product. The same move runs inside every chatbot, only with billions of weights. | DOT PRODUCT |
| 59 s | Narrator | In Python, it's the same model as before. You just give the table one more column. | picture / reaction |
| 66 s | Teacher | One trap. The weight for rooms means one more room, while everything else stays the same. | one more room: +200; everything else the same |
| 72 s | Robot | So I can't swap the city and blame the kitchen. | picture / reaction |
| 77 s | Teacher | Follow for more, and watch the full lesson on The Code Artist! | picture / reaction |

## Short 3: It Scored 10 Out of 10 Then Predicted Minus 10  (about 85 s)

Hook: 10 / 10 / then... MINUS 10?  ->  SCALE: 0 TO 5

| Time | Who | Says | Board |
|---|---|---|---|
| 0 s | Robot | I got ten out of ten! Then they asked one more question, and I said minus ten. | picture / reaction |
| 7 s | Teacher | The scale goes from zero to five. This is the most famous mistake in A I. | picture / reaction |
| 14 s | Narrator | Ten people drank coffee, and we measured their focus. It goes up, and then too much coffee brings it down. | picture / reaction |
| 22 s | Teacher | A straight line can't bend, so it misses. Let's add a squared column. Now the model can bend once. | line: misses; one bend: good |
| 30 s | Robot | That looks right! | picture / reaction |
| 31 s | Teacher | But you wanted a perfect score. So you used nine bends. | picture / reaction |
| 36 s | Robot | It touches every single dot. Zero mistakes! | nine bends: 10 / 10 |
| 39 s | Narrator | Now ask for four cups. The simple curve says about one. The perfect curve says minus ten. | simple: about 1; perfect: -10 |
| 46 s | Narrator | It didn't learn about coffee. It memorised ten people. That's called overfitting. | OVERFITTING |
| 51 s | Teacher | So we test on thirty new people. The simple curve is off by about half a point. The perfect one is off by two point four. | simple: off by 0.45; perfect: off by 2.4 |
| 61 s | Robot | Five times worse. With a perfect score! | picture / reaction |
| 65 s | Teacher | Look inside, and you'll see the warning sign. The simple model's weights are about four, and minus one. The perfect one's go up to fifteen hundred. | simple: 4 and -1; perfect: up to 1,501 |
| 75 s | Robot | I wasn't smart. I was just very, very tense. | picture / reaction |
| 79 s | Teacher | Follow for more, and watch the full lesson on The Code Artist! | picture / reaction |

## Short 4: This AI Needed a Leash  (about 86 s)

Hook: w = 1,501 / somebody stop me!  ->  PUT IT ON A LEASH

| Time | Who | Says | Board |
|---|---|---|---|
| 0 s | Robot | My weights went to one thousand, five hundred and one. Somebody stop me! | picture / reaction |
| 6 s | Teacher | Easy. We'll put you on a leash. It's called Ridge. | picture / reaction |
| 10 s | Narrator | A weight says how strongly a model reacts to a clue. Wild models have huge weights, and huge weights give crazy answers. | picture / reaction |
| 19 s | Teacher | So we add a price. The further a weight goes from zero, the more it costs. Like a stretchy leash on a dog. | picture / reaction |
| 28 s | Robot | How do I work that out? | picture / reaction |
| 31 s | Teacher | Normally, the best weight for our three flats is three over two. One point five. Ridge adds a number to the bottom. We call it lambda. | RIDGE: add to the bottom |
| 42 s | Robot | Lambda equals one. Three over three. One! | picture / reaction |
| 45 s | Teacher | Lambda equals four? | picture / reaction |
| 46 s | Robot | Three over six. Zero point five. | picture / reaction |
| 49 s | Teacher | Lambda equals one thousand? | picture / reaction |
| 51 s | Robot | Three over one thousand and two. Zero point zero zero three. Tiny, but not zero! | small, but never 0 |
| 57 s | Narrator | Now the wild model. Same ten dots, same nine bends. With a little Ridge, its mistake on new people drops from two point four, to about a half. | off by 2.4 -> 0.5 |
| 68 s | Robot | I'm calm. I'm so calm. | picture / reaction |
| 71 s | Teacher | Ridge doesn't remove clues. It just teaches all of them to lower their voice. | keeps every clue; turns them all down |
| 77 s | Robot | I'll keep the leash. It's my colour. | picture / reaction |
| 80 s | Teacher | Follow for more, and watch the full lesson on The Code Artist! | picture / reaction |

## Short 5: This AI Deleted Seven of My Ten Clues  (about 78 s)

Hook: 7 OF 10 CLUES / DELETED  ->  AND IT GOT BETTER

| Time | Who | Says | Board |
|---|---|---|---|
| 0 s | Robot | It deleted seven of my ten clues. And then it got better! | picture / reaction |
| 5 s | Teacher | That's the Lasso. The only model here brave enough to say: this is junk. | picture / reaction |
| 11 s | Narrator | We want to predict rent from ten clues. Rooms, distance and floor matter. The rest is junk, like a lucky number, or the pigeons on the roof. | picture / reaction |
| 22 s | Robot | I counted those pigeons for three days. | picture / reaction |
| 25 s | Teacher | Normal regression gives every clue a weight, even the pigeons. It thinks the weekday is worth half a point! | weekday: 0.5 ?! |
| 33 s | Teacher | Now switch on Lasso. | picture / reaction |
| 35 s | Robot | Seven perfect zeros! Goodbye, pigeons. | 7 perfect zeros |
| 37 s | Teacher | How does it reach zero? The normal best weight is three over two. Lasso takes lambda off the top. | LASSO: take from the top |
| 45 s | Robot | Lambda equals one. Two over two. One. | picture / reaction |
| 48 s | Teacher | Lambda equals three. | picture / reaction |
| 50 s | Robot | Three minus three. Zero! It's gone! | picture / reaction |
| 53 s | Narrator | Ridge divides, and dividing never reaches zero. Lasso subtracts, and subtracting does. That's the whole secret. | dividing: never 0; subtracting: 0 |
| 59 s | Narrator | On four hundred new flats, the average mistake falls from two point zero, to one point seven. With seven clues fewer. | normal: off by 2.0; Lasso: off by 1.7 |
| 68 s | Robot | So I worked less, and scored more. Finally, a role model. | picture / reaction |
| 72 s | Teacher | Follow for more, and watch the full lesson on The Code Artist! | picture / reaction |

## Short 6: Four Famous AI Models in One Fraction  (about 82 s)

Hook: 4 FAMOUS MODELS / 1 TINY FRACTION  ->  START: 3 / 2

| Time | Who | Says | Board |
|---|---|---|---|
| 0 s | Robot | Four famous models. Four scary names. One tiny fraction! | picture / reaction |
| 4 s | Teacher | Three over two. Change it in one place, and you get a different model. Watch. | picture / reaction |
| 11 s | Narrator | Three over two is normal regression. It's the best weight for our three flats. One point five. | picture / reaction |
| 18 s | Teacher | Add one to the bottom, and that's Ridge. It shrinks the weight. | picture / reaction |
| 23 s | Robot | Three over three. One. | picture / reaction |
| 25 s | Teacher | Take one off the top instead, and that's Lasso. It can push a weight all the way to zero. | picture / reaction |
| 32 s | Robot | Two over two. One again! | picture / reaction |
| 35 s | Teacher | Do both, and you get the Elastic Net. | picture / reaction |
| 38 s | Robot | Two over three. Zero point six seven! | picture / reaction |
| 41 s | Narrator | Why would you want both? Because of twins. Two clues that say nearly the same thing, like size in metres, and size in feet. | THE TWINS |
| 51 s | Teacher | Lasso keeps one twin, and drops the other. | Lasso: one stays |
| 55 s | Robot | That's cold. | picture / reaction |
| 56 s | Teacher | Elastic Net keeps both, and shares the work. Zero point eight six each. | Elastic Net: both stay |
| 61 s | Narrator | So remember it like this. Overlapping clues: Ridge. Mostly junk: Lasso. Junk and twins: Elastic Net. | picture / reaction |
| 68 s | Teacher | And if you can remember three over two, you can remember all four. | picture / reaction |
| 73 s | Robot | It was one model, wearing hats. | picture / reaction |
| 76 s | Teacher | Follow for more, and watch the full lesson on The Code Artist! | picture / reaction |
