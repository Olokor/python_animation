The Code Artist  |  SHORT 11  |  k = 1: why 100% is suspicious  |  9:16, about 2 min
Data (real, computed): make_moons(300, noise=0.32, random_state=1), test_size=0.3, random_state=1
  k=1  -> train 100%, test 79/90 = 87.8%
  k=5  -> train 90.5%, test 82/90 = 91.1%
  k=15 -> train 90.5%, test 80/90 = 88.9%

LOOP MAP (the point of this test)
  L1 MAIN   open 0:00  "100% and the teacher is NOT happy. Why?"                 close 1:25
  L2 MICRO  open 0:20  "Guess: which k wins on new data, 1, 5 or 15?"            close 1:05
  L3 MICRO  open 0:40  "Why does k=1 ALWAYS get 100% on practice?"               close 0:55
  L4 SERIES open 1:40  "There is a way to catch this without the test."          close in Short 10
  Stacking: L2 is open before L3 opens and closes; L4 opens as L1 closes.
  L4 is the only loop left open on purpose, and it points to a real next video.

TIME   WHO      LINE (screen text; spoken form in brackets when different)          LOOP / VISUAL
0:00   MODEL    "I scored 100%! Perfect! Zero mistakes!"                             [OPEN L1] banner "100% = BAD?", confetti
0:03   TEACHER  "One hundred percent. On the practice questions. Sit down."         second banner, robot's confetti falls flat
0:06   MODEL    "Why is nobody clapping?"                                            rimshot
0:08   NAR      "Our model looks at the closest neighbour and copies its colour.     board: moons dots, one new dot, line to nearest
               That is k equals one. One neighbour."
0:20   TEACHER  "Let's test k = 1, 5 and 15. Guess which wins on new points."        [OPEN L2] three cards pop: k=1 k=5 k=15
               (k equals one, five and fifteen)
0:26   MODEL    "One! It got one hundred percent!"                                   robot slams card k=1, ding
0:30   TEACHER  "Hold on to that guess."                                             card k=1 glows, stays on board
0:33   MODEL    "Wait. Did I study, or did I just memorise?"                         -
0:40   TEACHER  "Here's a puzzle. On practice data, k = 1 can NEVER be wrong.        [OPEN L3] robot scratches head
               Why?" (k equals one)
0:46   MODEL    "Because I'm a genius?"                                              trombone
0:49   TEACHER  "Because every practice point's nearest neighbour is... itself.      [CLOSE L3] robot at board, points a dot,
               Distance zero."                                                       circle shrinks to the dot itself, "d = 0"
0:55   NAR      "So one hundred percent on practice proves nothing. It just looked   board: "100% = looked up the answer"
               up its own answer."
1:00   TEACHER  "Now the real exam. Ninety new points it has never seen."           test dots appear, buzz
1:05   NAR      "k equals one: seventy-nine out of ninety. k equals five:            [CLOSE L2] bars grow from the real
               eighty-two. k equals fifteen: eighty."                                scores: 79, 82, 80 ; k=5 wins, ding
1:12   MODEL    "My one hundred percent hero... came LAST?"                          robot card k=1 cracks, burst + shake
1:15   CODE     knn = KNeighborsClassifier(k).fit(X_train, y_train)                 code panel, typing x3, output:
               print(k, knn.score(X_train,y_train), knn.score(X_test,y_test))       "1 1.000 0.878 / 5 0.905 0.911 / 15 0.905 0.889"
1:25   TEACHER  "That's why I wasn't clapping. Perfect on practice usually means   [CLOSE L1] callback: the 100% banner
               it memorised the noise."                                              from 0:00 gets a red "OVERFIT?" stamp
1:33   MODEL    "So I was the kid who memorised the answer sheet."                   rimshot
1:36   NAR      "A good model does a bit worse on practice, and better on the       one-line takeaway on board
               real thing."
1:40   TEACHER  "But we cheated too. We used the exam to pick k. There's a way      [OPEN L4] board: "pick k WITHOUT the test?"
               to choose without peeking."
1:46   MODEL    "Show me!"                                                           -
1:47   TEACHER  "Next short."                                                       stamp "k = 1", whistle
1:49   NAR      "Follow for more, and watch the full lesson on The Code Artist!"     end card

CAPTION: My AI scored 100% and that was the worst news. k = 1 explained with real numbers. Which k would you pick: 1, 5 or 15?
HASHTAGS: #machinelearning #knn #overfitting #datascience #shorts
