"""
MindScope — The Psychology of Money
Full narration script. Every on-screen beat is timed against these segments.

Each segment: (segment_id, text[, extra_pause_seconds])
extra_pause adds breathing room after the line (used for emphasis).
Edit text here, then re-run sync_voiceover.py (and optionally re-render) to keep sync.
"""

VOICE = "en-US-GuyNeural"
RATE = "+5%"
VOLUME = "+0%"

CHAPTERS = {
# ─────────────────────────────────────────────────────────────────────────────
"ch01": {
"title": "The Invisible Force Behind Money",
"segments": [
("c1_01", "Imagine giving two people exactly the same salary. The same investment opportunity. The same amount of time.", 0.6),
("c1_02", "Ten years later, one of them has built real wealth. The other is still struggling, still waiting for next month's paycheck to fix this month's problems."),
("c1_03", "What happened? Did one of them become smarter? Did one discover a secret investment the other never heard about? Or was something else happening all along, quietly, in the background, every single day?", 1.0),
("c1_05", "Let's meet them. This is Alex. And this is Jordan. Same age, same city, same job title. Each takes home four thousand dollars a month."),
("c1_06", "On paper, they're identical. Any spreadsheet would predict the same future for both of them. But spreadsheets don't make decisions. People do.", 0.6),
("c1_07", "Month one. Alex sets aside six hundred dollars before spending anything, and quietly moves it into a simple, diversified investment. Jordan gets paid, feels the relief, and celebrates. A new watch. Dinner with friends. Nothing outrageous."),
("c1_08", "Month six. Jordan's car feels old next to a colleague's new one. A loan solves that. Alex keeps the old car, keeps the six hundred dollars moving, and barely thinks about it."),
("c1_09", "Year two. Both get a raise. Jordan's lifestyle rises to meet it, almost instantly. Alex lets some of it improve daily life, and sends the rest to the same quiet place as before."),
("c1_10", "Notice something. None of these decisions look dramatic. No single choice ruins Jordan, and no single choice makes Alex rich. Each one is small, reasonable, and easy to justify."),
("c1_11", "But decisions don't stay small. They stack. And over time, the gap between two identical salaries starts to look like the gap between two completely different lives.", 0.6),
("c1_12", "After ten years, in this illustrative example, Alex's steady six hundred dollars a month, growing at a hypothetical seven percent a year, has become roughly one hundred and four thousand dollars. Jordan has good memories, a car worth a fraction of what was paid for it, and a credit card balance that never quite goes away."),
("c1_13", "Same salary. Same opportunities. Same time. The difference wasn't intelligence, and it wasn't luck. It was behaviour. Thousands of small decisions, each one shaped by something most of us never examine.", 0.8),
("c1_14", "That something is psychology. And here's the uncomfortable part. Knowing the math of money doesn't protect you from it. Plenty of brilliant people, doctors, engineers, even finance professionals, make money decisions that make no mathematical sense."),
("c1_15", "So in this documentary, we're going to ask a simple question with a complicated answer. What role does the mind play in financial success? Why do smart people make terrible money decisions? And what, if anything, can we do about it?", 0.6),
("c1_16", "To answer that, we have to start with something most people never question. What money actually means to us.", 0.8),
]},
# ─────────────────────────────────────────────────────────────────────────────
"ch02": {
"title": "Money Is Emotional, Not Just Mathematical",
"segments": [
("c2_01", "Here's a strange fact about money. It's one of the most precisely measured things in human life. Counted to the cent, tracked by banks, taxed by governments. And yet almost nobody experiences it as just a number."),
("c2_02", "Hand the same thousand dollars to four different people, and watch what happens."),
("c2_03", "To the first, it's security. A buffer between them and the next emergency. To the second, it's freedom. A chance to take a risk, or to say no to a bad job. To the third, it's status. Proof to the world that they're doing well. And to the fourth, it's power. Control over a situation that once controlled them."),
("c2_04", "Same notes. Same amount. Four completely different meanings. And the meaning, not the math, is what drives the decision that comes next.", 0.6),
("c2_05", "Where do these meanings come from? Very often, from experiences we had long before we earned our first paycheck."),
("c2_06", "A child who watched their parents argue about bills may grow into an adult who hoards cash, even when that cash would be better put to work. A child who grew up with plenty may treat money as something that will always be there. Neither is irrational. Each is responding to the world they learned."),
("c2_07", "Economists Ulrike Malmendier and Stefan Nagel found evidence of this at scale. People who lived through periods of poor stock market returns tended to take less financial risk for years afterwards, and were less likely to own stocks at all. The returns they personally lived through shaped their behaviour more than the long run history they could have read about."),
("c2_08", "Think of it like an iceberg. Above the surface is what everyone can see. What we buy, what we save, how we invest. That's behaviour."),
("c2_09", "But beneath the waterline sits the far larger part. Beliefs we absorbed in childhood. Fears left over from hard times. The need to feel safe, or respected, or free. Comparisons with the people around us. Most of our financial decisions are steered from down here, where we rarely look.", 0.6),
("c2_10", "This explains something that confuses a lot of people. If money problems were simply about not having enough, then earning more would fix them. Often, it doesn't."),
("c2_11", "Consider players in America's National Football League. Many earn more in a few seasons than most people earn in a lifetime. Yet a 2015 study by Kyle Carlson and colleagues found that roughly sixteen percent of players filed for bankruptcy within twelve years of retiring. And remarkably, how much they had earned, and how long their careers lasted, did little to reduce that risk."),
("c2_12", "Income is what flows in. Wealth is what stays. And what stays depends heavily on behaviour, which depends heavily on psychology.", 0.6),
("c2_13", "Of course, it's important to be honest here. A higher income genuinely makes building wealth easier, and many people struggle because they simply don't earn enough to cover the basics. Psychology isn't the whole story. But for a great many people, it's the part of the story they have the most control over."),
("c2_14", "And nowhere is that psychology more visible than in the moment we decide to spend.", 0.8),
]},
# ─────────────────────────────────────────────────────────────────────────────
"ch03": {
"title": "The Psychology of Spending",
"segments": [
("c3_01", "Picture the end of a long, frustrating day. You open an app on your phone, and within ninety seconds you've bought something you didn't plan to buy. Before it even arrives, the good feeling has already started to fade. Why does that happen?", 0.6),
("c3_02", "Part of the answer lies in how the brain handles rewards. The chemical messenger dopamine is often called the pleasure chemical, but that's an oversimplification. Research suggests it's more closely tied to anticipation, to wanting, and to learning which actions lead to rewards, than to the pleasure of the reward itself."),
("c3_03", "That's why browsing, adding to cart, and waiting for a delivery can feel more exciting than actually owning the thing. The anticipation is the hook. Then the excitement fades, we adjust, and the loop invites us to start again."),
("c3_04", "Psychologists call our preference for smaller rewards now over larger rewards later present bias. A hundred dollars today feels more real than a hundred and twenty next year, even when waiting is clearly the better deal. In a world where the future was uncertain, grabbing the reward in front of you often made sense. In a world of one click checkout, that same instinct can quietly drain a bank account."),
("c3_05", "Now add something else to the mix. Much of what we buy isn't really about the object at all. It's about what the object says about us.", 0.4),
("c3_06", "Over a century ago, the economist Thorstein Veblen described conspicuous consumption. Spending that's meant to be seen. Today it looks like the new phone bought mostly because everyone else has one, or the car chosen for the parking lot more than for the commute."),
("c3_07", "The pull of comparison is surprisingly strong. A study of the Dutch Postcode Lottery found that when a household won, its next door neighbours became more likely to buy a new car themselves. And research from Canada found that the larger a lottery prize someone won, the more likely their close neighbours were to later go bankrupt. The neighbours' income hadn't changed at all. What changed was what felt normal."),
("c3_08", "Here's where it gets really expensive. When income rises, spending tends to rise right alongside it. This is called lifestyle inflation, or lifestyle creep."),
("c3_09", "Watch these two lines. Salary goes up, and spending follows, almost step for step. Each raise feels like progress. But the gap between the two lines, the only part that can ever become savings, barely moves.", 0.6),
("c3_10", "Psychologists describe a related idea called the hedonic treadmill. We adapt to improvements remarkably fast. The bigger apartment, the nicer car, the upgraded phone. They feel wonderful for a while, and then they simply become normal. To feel that lift again, we need the next upgrade. We keep running, but we stay in the same place."),
("c3_11", "And then there's an entire industry built around these instincts. Limited time offers that manufacture urgency. Countdown timers. Buy now, pay later options that soften the pain of paying. And social proof, telling us that thousands of other people have already bought."),
("c3_12", "None of this means people are foolish, or that spending is bad. Spending on things you genuinely value is one of the best uses of money. The problem is spending driven by triggers you never noticed, for reasons you never chose.", 0.6),
("c3_13", "Because for every impulse to gain something, the human mind carries an even stronger impulse. The fear of losing it.", 0.8),
]},
# ─────────────────────────────────────────────────────────────────────────────
"ch04": {
"title": "Why We Fear Losing Money",
"segments": [
("c4_01", "Let's run a quick experiment. Just answer honestly. Imagine you've been handed one thousand dollars. Now choose. Option A. You receive another five hundred dollars, guaranteed. Option B. We flip a coin. Heads, you win another thousand. Tails, you win nothing."),
("c4_02", "Take a second. Which one do you pick?", 1.6),
("c4_03", "Look at the expected value. Half the time you'd gain a thousand, half the time nothing. On average, five hundred. Exactly the same as the guaranteed option. Yet most people grab the sure thing. When gains are on the table, we tend to play it safe."),
("c4_04", "Now let's change one thing. This time, imagine you've been handed two thousand dollars. Option A. You lose five hundred, guaranteed. Option B. A coin flip. Heads, you lose a thousand. Tails, you lose nothing.", 1.0),
("c4_05", "Notice where you actually end up. Take the sure option in either version, and you walk away with fifteen hundred dollars. Take the gamble in either version, and you have an even chance of ending with one thousand, or two thousand. The outcomes are identical. Only the words changed."),
("c4_06", "And yet, in the loss version, most people suddenly reach for the gamble. A sure loss feels so painful that we'll take on extra risk just for a chance to avoid it. Daniel Kahneman and Amos Tversky documented exactly this pattern in their 1979 paper on prospect theory, one of the most influential papers in the history of economics."),
("c4_07", "This is called a framing effect. The same choice, described as a gain or as a loss, can produce opposite decisions.", 0.6),
("c4_08", "At the heart of it sits loss aversion. Losses tend to hurt more than equivalent gains feel good. In later work, Tversky and Kahneman estimated that losses weigh roughly twice as heavily as gains. Losing five hundred dollars can sting about as much as winning a thousand would please you."),
("c4_09", "Picture it as a curve. Gains rise gently. Losses fall away steeply. That tilt in the emotional scale quietly shapes a huge range of financial behaviour.", 0.4),
("c4_10", "Take investing. Imagine you own two stocks. One is up thirty percent. The other is down thirty percent. You need cash. Which one do you sell?", 1.0),
("c4_11", "Most investors sell the winner. Locking in a gain feels good, and selling the loser would make the loss real. Researchers call this the disposition effect. Hersh Shefrin and Meir Statman described it in 1985, and Terrance Odean later found it in the trading records of thousands of brokerage accounts. Investors were more likely to sell winners than losers, and the winners they sold tended to outperform the losers they kept."),
("c4_12", "Then there's the sunk cost fallacy. Money that's already spent, and can't be recovered, shouldn't influence future choices. But it does. In a classic 1985 study, Hal Arkes and Catherine Blumer found that people who paid full price for theatre season tickets attended more performances than people who'd been given a discount at random. The money was gone either way. The feeling of wasting it kept them coming."),
("c4_13", "In everyday life, it's the course we keep paying for, the failing business we keep funding, the old car we keep repairing because we've already put so much into it."),
("c4_14", "And beneath all of this sits the fear of uncertainty. Many people leave money sitting in cash for years, not because they've analysed the options, but because doing nothing feels safer than a decision that might go wrong. Sometimes it is safer. But inflation slowly eats the value of idle cash. Doing nothing is still a decision, with its own cost."),
("c4_15", "Fear can freeze us. But there's an opposite force that can be even more dangerous, because it feels like opportunity.", 0.8),
]},
# ─────────────────────────────────────────────────────────────────────────────
"ch05": {
"title": "The Greed Trap",
"segments": [
("c5_01", "Everyone knows someone who got in early. A friend who bought something obscure, watched it soar, and now can't stop talking about it. And every time you hear that story, a small question appears. What if I'm missing out?", 0.6),
("c5_02", "That feeling has a name. Fear of missing out. And when it spreads through a crowd, it can produce one of the most dramatic events in finance. A speculative bubble."),
("c5_03", "To see how a bubble works, let's build one. What follows is a fictional, illustrative scenario. It is not a prediction about any real asset. Our imaginary asset is called Nova.", 0.4),
("c5_04", "Stage one. A new opportunity emerges. Nova is built on a genuinely interesting idea, and a small group of early believers buys in at one dollar."),
("c5_05", "Stage two. Early investors make money. The price climbs to five dollars, then ten. The people who got in early have real profits, and real stories to tell."),
("c5_06", "Stage three. Social media amplifies the excitement. Screenshots of gains spread. Headlines appear. Every story of someone getting rich becomes an advertisement for buying more."),
("c5_07", "Stage four. More people pile in. Many of them aren't buying because they understand Nova. They're buying because the price is rising, and the rising price itself has become the reason."),
("c5_08", "Stage five. Prices detach from fundamentals. Whatever Nova might really be worth, the price is now driven by the hope that someone else will pay more tomorrow. Economists sometimes call this the greater fool dynamic."),
("c5_09", "Stage six. Panic begins. Growth stalls. A few large holders quietly sell. Then a bad headline lands, and suddenly everyone who was buying out of excitement starts selling out of fear."),
("c5_10", "Stage seven. The bubble collapses. The price falls far faster than it rose. And the people who arrived last, often the ones who could least afford it, absorb most of the losses.", 0.8),
("c5_11", "Nova isn't real. But the pattern is. Historians still debate how extreme the Dutch tulip mania of the sixteen thirties really was. But the South Sea Bubble of seventeen twenty ruined many investors, and Isaac Newton himself is reported to have lost a large sum. Closer to our time, the technology heavy Nasdaq index peaked in March of the year two thousand, then lost nearly eighty percent of its value over the next two and a half years."),
("c5_12", "Why do intelligent people keep getting caught? Because a bubble doesn't feel like a bubble from the inside. It feels like evidence. Every rising day seems to prove the believers right, and the sceptics wrong.", 0.4),
("c5_13", "Greed also distorts how we see probability. A small chance of a life changing gain feels much bigger than it really is. It's the same psychology that sells lottery tickets. And it can turn investing into something closer to gambling. Frequent trading. Chasing tips. Betting on whatever moved yesterday."),
("c5_14", "Economists Brad Barber and Terrance Odean studied tens of thousands of household brokerage accounts in the nineteen nineties. The households that traded the most earned noticeably lower returns, after costs, than the market as a whole. More activity didn't mean more skill. Often, it meant more emotion."),
("c5_15", "And that's the deeper problem with extraordinary promises. A plan that offers steady, unglamorous progress can't compete, emotionally, with a story about doubling your money in a month. So people abandon sensible plans, not because the plans stopped working, but because they stopped feeling exciting."),
("c5_16", "Which raises an interesting question. If quick riches are mostly an illusion, what actually builds wealth? The answer is almost boring. And it's one of the most powerful forces in finance.", 0.8),
]},
# ─────────────────────────────────────────────────────────────────────────────
"ch06": {
"title": "The Power of Compounding and Patience",
"segments": [
("c6_01", "Here's a puzzle. Take one thousand dollars, and let it grow at eight percent a year. After thirty years, how much do you think you'd have? Three thousand? Five thousand?", 0.8),
("c6_02", "Before we answer, one important note. Eight percent is a hypothetical, illustrative rate. It is not a guaranteed return, and real investments rise and fall, sometimes sharply, from year to year. We're using a steady rate only to make the mathematics visible, and we're ignoring fees, taxes, and inflation, which all matter in real life."),
("c6_03", "Let's start with simple interest. Each year, you earn eight percent of your original thousand dollars. That's eighty dollars. Every year. Like clockwork."),
("c6_04", "After thirty years, thirty times eighty is two thousand four hundred, plus your original thousand. Three thousand four hundred dollars. Steady. Predictable. A straight line.", 0.4),
("c6_05", "Now compound interest. The difference is one small idea. The returns you earn get reinvested, and start earning returns of their own."),
("c6_06", "Year one. A thousand dollars earns eighty. Now you have one thousand and eighty. Year two. You earn eight percent of one thousand and eighty, which is eighty six dollars and forty cents. A little more than before, because last year's growth is now working too."),
("c6_07", "That's the whole engine, captured in one formula. A equals P, times one plus r, raised to the power of t. P is your starting principal. r is the annual rate. t is time, in years. And A is where you end up."),
("c6_08", "Plug in our numbers. One thousand, times one point zero eight, to the power of thirty. The answer is about ten thousand and sixty three dollars. Roughly three times what simple interest produced, from exactly the same starting point.", 0.8),
("c6_09", "Look at the shape of these two curves. Simple interest climbs in a straight line. Compound growth starts out almost identical. So similar in the early years that you could easily dismiss it. Then it bends upward. And keeps bending."),
("c6_10", "Here's the part that surprises people. In the first ten years, our thousand dollars grows by about eleven hundred and sixty dollars. In the last ten years, it grows by about five thousand four hundred. Same rate. Same money. The difference is time.", 0.6),
("c6_11", "A handy shortcut is the rule of seventy two. Divide seventy two by the growth rate to estimate how long money takes to double. At eight percent, that's about nine years. So over thirty years, money doubles a little more than three times. One thousand. Two thousand. Four thousand. Eight thousand. And beyond."),
("c6_12", "Now let's see what this means for real behaviour. Meet two savers. Sam starts at twenty five, invests two thousand dollars a year for just ten years, then stops completely and never adds another dollar. Riley waits until thirty five, then invests two thousand dollars a year for thirty years, all the way to sixty five."),
("c6_13", "Sam contributes twenty thousand dollars. Riley contributes sixty thousand. Three times as much. At the same hypothetical eight percent, who has more at sixty five?", 1.2),
("c6_14", "Sam. About two hundred and ninety one thousand dollars, compared with about two hundred and twenty seven thousand for Riley. Sam put in a third of the money, but gave it ten more years to compound. In this example, time did more of the work than the extra contributions.", 0.6),
("c6_15", "This is why patience is such a powerful financial advantage, and why it's so hard to practise. Compounding rewards you most at the end, but asks for discipline at the beginning, when the results look tiny and unimpressive."),
("c6_16", "It also explains why the greed trap is so costly. Every time someone abandons a steady plan to chase a quick win, or panics and sells in a downturn, they risk interrupting the very process doing the heavy lifting. Compounding doesn't need you to be brilliant. It needs you not to interrupt it."),
("c6_17", "And remember, compounding works in both directions. Credit card debt at twenty percent or more compounds against you just as relentlessly. The same curve that builds wealth can bury it.", 0.6),
("c6_18", "So if patience is the engine, why don't more people stay patient? Part of the answer has nothing to do with willpower. It has to do with who, and what, surrounds us.", 0.8),
]},
# ─────────────────────────────────────────────────────────────────────────────
"ch07": {
"title": "Your Financial Environment Shapes You",
"segments": [
("c7_01", "We like to think our financial decisions are our own. We compare prices, weigh options, and choose. But much of the time, we're quietly copying the people around us."),
("c7_02", "Our first financial teachers are usually our families. Long before anyone explains a budget, children watch how adults handle money. Whether bills are discussed openly or hidden. Whether shopping is a treat, a habit, or a source of stress. Research on financial socialisation consistently finds that parents are among the strongest early influences on how people later save, spend, and borrow."),
("c7_03", "Then come our peers. Friends set the default for what a normal weekend costs, what car seems reasonable, what counts as a real holiday. It's hard to save when everyone around you is spending freely, because saving starts to feel like missing out."),
("c7_04", "We can picture this as a network. Each person is a node, connected to friends, family, and colleagues. When one node changes its behaviour, the change can ripple outward. Spending habits, saving habits, even attitudes toward debt, travel along these connections.", 0.4),
("c7_05", "But the environment isn't only people. It's also the systems around us. And some of the most striking evidence in behavioural economics comes from changing those systems."),
("c7_06", "In 2001, Brigitte Madrian and Dennis Shea studied a company that switched its retirement plan from opt in to automatic enrolment. Employees could still leave at any time. Nothing was forced. Yet participation among new employees jumped dramatically, simply because the default had changed."),
("c7_07", "Richard Thaler and Shlomo Benartzi went further, with a program called Save More Tomorrow. Instead of asking people to save more today, it asked them to commit part of their future pay raises to savings. At the first company to adopt it, participants' average savings rate rose from about three and a half percent to more than thirteen percent in under four years."),
("c7_08", "The lesson is powerful. People didn't suddenly become more disciplined. Their environment made the better choice the easier one.", 0.6),
("c7_09", "Let's watch this happen to one person. Remember Jordan, from the beginning of our story? Jordan's world is full of signals pushing toward spending. Friends who upgrade constantly. Shopping apps on the home screen. Payday treated as a celebration."),
("c7_10", "Now imagine Jordan makes a few changes. Savings now move automatically on payday, before the money can be spent. A couple of shopping apps get deleted. Weekends shift toward friends who enjoy cheaper plans. Hiking. Cooking. Games at home. And Jordan starts following people who talk honestly about money, instead of performing wealth."),
("c7_11", "None of these changes require heroic willpower. They change what's easy, what's visible, and what feels normal. And slowly, almost without noticing, Jordan's behaviour starts to shift.", 0.6),
("c7_12", "Financial education matters too. Research on financial literacy suggests that people who understand interest, inflation, and diversification tend to plan and save more. Though knowledge alone rarely changes behaviour unless it's paired with habits and the right environment."),
("c7_13", "Which brings us to the practical question. If psychology shapes so much of our financial lives, how do we build a mindset that works with it, instead of against it?", 0.8),
]},
# ─────────────────────────────────────────────────────────────────────────────
"ch08": {
"title": "Building a Better Financial Mindset",
"segments": [
("c8_01", "There's no single strategy that's right for everyone. Incomes, obligations, risks, and goals differ enormously. But some principles hold up across a wide range of lives. Think of them less as rules, and more as ways of working with your own psychology. Here are ten.", 0.4),
("c8_02", "One. Separate needs from wants. Needs keep your life running. Housing, food, transport, healthcare. Wants make life enjoyable. Both are legitimate. The trouble starts when wants quietly get relabelled as needs. A short pause before buying, asking which one this is, creates room for a deliberate choice."),
("c8_03", "Two. Develop a saving habit. At first, consistency matters more than the amount. Many people find it works best to pay themselves first, moving savings automatically on payday, so the decision is made once instead of every month. Even a small percentage builds the habit, and the habit is what grows."),
("c8_04", "Three. Understand risk before investing. Every investment carries risk, and higher potential returns usually come with bigger potential losses. Before buying anything, ask. How could this go wrong? How much could I lose? Could I live with that? If you can't explain an investment simply, that's a signal to slow down."),
("c8_05", "Four. Avoid emotional financial decisions. Fear and excitement are both terrible financial advisors. One practical defence is a waiting rule. For any large purchase or investment move, wait a set time, say forty eight hours, before acting. Strong emotions fade quickly. Good decisions usually survive the wait."),
("c8_06", "Five. Build an emergency fund. A common guideline is three to six months of essential expenses, though the right amount depends on your situation. An emergency fund isn't only financial protection. It's psychological protection. A surprise bill no longer forces you into debt, or into selling investments at the worst possible moment."),
("c8_07", "Six. Think in decades rather than days. Daily price movements are noise. A decade of consistent habits is signal. Zoom out, and many of the moments that felt catastrophic shrink into small dips on a much longer line."),
("c8_08", "Seven. Avoid comparing your financial journey with others. You see other people's spending, not their debts. The neighbour's new car tells you nothing about their savings, their stress, or their loan. Comparison measures your full reality against someone else's highlight reel."),
("c8_09", "Eight. Understand four building blocks. Income, assets, liabilities, and net worth. Income is money flowing in. Assets are things you own that hold or produce value, like savings, investments, or property. Liabilities are what you owe. And net worth is simply assets, minus liabilities."),
("c8_10", "Here's an example. Someone earns a high salary, and owns a house worth five hundred thousand dollars and a car worth forty thousand. Impressive. But they owe four hundred and sixty thousand on the mortgage, and forty five thousand on the car and credit cards. Their net worth is thirty five thousand dollars. A high income and expensive possessions don't automatically mean wealth.", 0.4),
("c8_11", "Nine. Develop financial discipline. Discipline isn't about punishing yourself. It's about designing a system you can keep following on the days you don't feel motivated. Automatic transfers, clear spending limits, and regular check ins carry you through the moments when willpower doesn't."),
("c8_12", "Ten. Focus on sustainable wealth creation. The goal isn't to get rich as fast as possible. It's to build something durable. Steady saving, reasonable risks, sensible diversification, and enough flexibility to live a good life along the way. A plan you can stick to for thirty years beats a perfect plan you abandon in three.", 0.6),
("c8_13", "And one honest reminder. These are general principles, not personalised advice. For decisions that really matter, like large investments, retirement planning, or managing serious debt, it's worth speaking with a qualified, independent professional who understands your full situation."),
("c8_14", "Principles are helpful. But they make the most sense when you see how all the pieces of a financial life connect. So let's put the whole system together.", 0.8),
]},
# ─────────────────────────────────────────────────────────────────────────────
"ch09": {
"title": "The Wealth Equation",
"segments": [
("c9_01", "If we strip everything down, what actually determines how much wealth a person builds? Not one thing. A system of forces, constantly interacting.", 0.4),
("c9_02", "Start with income. The money flowing in. Then spending. The money flowing out. The difference between them is saving, and saving is the only part of income that can ever become wealth."),
("c9_03", "Saving then flows into investing, where money can grow. Time multiplies whatever you invest, through compounding. And risk sits alongside, shaping both the potential growth and the potential losses."),
("c9_04", "And surrounding every one of these is behaviour. Behaviour decides how much of your income you spend, whether you invest or hesitate, how much risk you take, and whether you give time the chance to work. It's the one factor that touches all the others.", 0.6),
("c9_05", "You could summarise it like this. Wealth grows from the gap between what you earn and what you spend, multiplied by time and growth, and shaped at every step by behaviour. It's not a precise formula. It's a way of seeing the system."),
("c9_06", "Let's test it with two people. Morgan is a high earner, bringing in two hundred and fifty thousand dollars a year. Casey earns sixty thousand."),
("c9_07", "Morgan's lifestyle has grown to match the income. A large mortgage. Two luxury cars. Expensive holidays. Private memberships. Morgan saves about two percent. Roughly five thousand dollars a year."),
("c9_08", "Casey lives comfortably, but deliberately, and saves fifteen percent. Nine thousand dollars a year. Automatically. Every year."),
("c9_09", "Now give both of them twenty years, at the same hypothetical six percent annual return. Morgan's savings grow to roughly one hundred and eighty four thousand dollars. Casey's grow to roughly three hundred and thirty one thousand. The person earning less than a quarter of the income ends up with nearly twice the invested wealth.", 0.6),
("c9_10", "And because Morgan's lifestyle depends on that high income, Morgan is also more fragile. A job loss or health problem would hit far harder, while Casey's savings and lower fixed costs provide breathing room."),
("c9_11", "But this is exactly where we need to be careful. This example doesn't mean high earners are careless, or that anyone can build wealth just by thinking differently. Income matters enormously. Someone earning too little to cover rent, food, and childcare cannot save their way to security through mindset alone."),
("c9_12", "Structural factors, like wages, the cost of housing, access to education, healthcare costs, discrimination, and where someone happens to be born, shape what's possible long before psychology enters the picture. Recognising that behaviour is powerful doesn't mean blaming people for circumstances they didn't choose."),
("c9_13", "What it does mean is this. Within whatever circumstances we face, behaviour is the lever most of us can actually reach. It decides how much of our income becomes security, and how much simply passes through our hands.", 0.6),
("c9_14", "Which leads us to the final, and perhaps the most important, realisation of all.", 1.0),
]},
# ─────────────────────────────────────────────────────────────────────────────
"ch10": {
"title": "The Final Realization",
"segments": [
("c10_01", "Let's go back to where we started. Two people. Same salary. Same opportunity. Same amount of time. One built wealth. One kept struggling.", 0.6),
("c10_02", "We've seen why. Not because one was smarter, but because money runs through the mind before it ever reaches a bank account. Through childhood memories and hidden beliefs. Through the pull of comparison and the pain of loss. Through the thrill of greed, the quiet power of patience, and the people and systems around us."),
("c10_03", "And the hopeful part is that behaviour can change. Not overnight, and not through willpower alone, but through small decisions, repeated, in an environment designed to make them easier. The same compounding that turns small savings into wealth also turns small habits into a different life.", 1.0),
("c10_04", "Money is often treated as a mathematical problem. Earn more. Spend less. Invest the difference.", 1.0),
("c10_05", "But knowing the mathematics and actually living by it are two very different things.", 1.2),
("c10_06", "You can understand compound interest and still spend everything you earn.", 0.8),
("c10_07", "You can understand risk and still make decisions out of fear.", 0.8),
("c10_08", "You can know that patience builds wealth and still chase the next opportunity promising instant riches.", 1.4),
("c10_09", "The real challenge is not simply learning how money works.", 1.0),
("c10_10", "It is understanding how you work when money is involved.", 1.8),
("c10_11", "Because before money becomes a number in your bank account, it is a decision in your mind.", 2.5),
("c10_12", "This has been MindScope. Explore ideas. Understand the world.", 1.0),
]},
}


def all_segments():
    for ch, data in CHAPTERS.items():
        for seg in data["segments"]:
            sid, text = seg[0], seg[1]
            pause = seg[2] if len(seg) > 2 else 0.0
            yield ch, sid, text, pause


SEGMENT_TEXT = {sid: text for _, sid, text, _ in all_segments()}
SEGMENT_PAUSE = {sid: p for _, sid, _, p in all_segments()}
