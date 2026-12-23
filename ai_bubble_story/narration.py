"""narration.py - "Is the AI Boom a Bubble? Alex and the Oven" (MindScope). ASCII only.

Story first: one baker, one oven, four questions. The real numbers come in as the bridge from
the story to the real companies. Numbers are written as words so the voice reads them well.
No sponsors, no subscribe lines, no teasers.
"""

NARRATION = {}

NARRATION["long"] = {
    # ------------------------------------------------------------ 1  hook
    "h_a": "Meet Alex. He runs a small bakery, and every morning there is a line out the door.",
    "h_b": "One day he gets a big idea. Buy a giant oven, and bake ten times more bread.",
    "h_c": "The oven costs one hundred thousand dollars. So he borrows the money from the bank.",
    "h_d": "And here is the thing. Every baker in town has the same idea. Every one of them is ordering a giant oven, as fast as the factory can build them.",
    "h_e": "Now swap the ovens for computer chips, and the bakers for the biggest tech companies on Earth.",
    "h_f": "Meta plans to spend up to one hundred and forty five billion dollars this year. Microsoft spent thirty seven and a half billion in a single quarter.",
    "h_g": "Is that a smart expansion, or a bubble? Alex's oven can tell us. It all comes down to four questions.",

    # ------------------------------------------------------------ 2  question one: how long does it last
    "l_a": "Question one. How long will the oven last?",
    "l_b": "Ovens wear out. Every year, a few more cracks, a bit more rust.",
    "l_c": "Say Alex expects it to last six years. He has to earn back the one hundred thousand, plus the interest on his loan.",
    "l_d": "Spread over six years, that is about twenty three thousand dollars a year, just to break even.",
    "l_e": "But what if it only lasts three years? Now it is forty thousand dollars a year. Same oven. Same price. Seventy five percent more pressure.",
    "l_f": "Short life, high hurdle. Remember that, because everything else builds on it.",
    "l_g": "And a computer chip? A newer, faster chip comes out, and the old one is suddenly worth less. So does a chip last four years? Six? Nobody knows for sure.",

    # ------------------------------------------------------------ 3  the accountant
    "a_a": "Here is where it gets interesting. Alex has an accountant.",
    "a_b": "The accountant says, we will spread the oven's cost over its life, and call each slice a yearly expense.",
    "a_c": "If the life is four years, the expense is twenty five thousand a year. If it is six years, under seventeen thousand.",
    "a_d": "Same oven. Same cash gone. But now the bakery looks eight thousand dollars more profitable every year, because of one number on a form.",
    "a_e": "Some investors say the tech giants are doing exactly this. One of them, Michael Burry, estimates the profit boost at one hundred and seventy six billion dollars.",
    "a_f": "The companies disagree. Alphabet stretched its servers from four years to six. Amazon went the other way, from six to five. Nvidia says four to six years is fair.",
    "a_g": "Who is right? Nobody can look inside the oven yet. That is the first big argument.",

    # ------------------------------------------------------------ 4  question two: power
    "p_a": "Question two. An oven is useless without electricity.",
    "p_b": "Alex orders the oven, and calls the power company. They say, we can connect you in five years.",
    "p_c": "Five years. The oven sits in the dark, losing value every day.",
    "p_d": "Suppose, as an illustration, the oven loses half its value every two years. After five years of waiting, it is worth less than a fifth.",
    "p_e": "This is not only a story. In Virginia, the utility Dominion has told data centers to expect waits of four to seven years for big connections.",
    "p_f": "In Texas, the grid operator is tracking more than four hundred and thirty eight gigawatts of requests. The all time record demand is about ninety one.",
    "p_g": "Most of those requests will never be built. But if only one in five is real, the grid has to double. Wires, transformers and turbines cannot be built that fast.",
    "p_h": "That is the second big argument. The bull says demand is enormous. The bear says the power line is the limit. Both can be right about the same number.",

    # ------------------------------------------------------------ 5  question three: who pays
    "w_a": "Question three. Who is actually paying for all these ovens?",
    "w_b": "Imagine the oven maker says to Alex, I will lend you the money. Just buy my ovens.",
    "w_c": "Alex buys ten ovens. The maker's sales jump, and the boss tells the world, look, demand is exploding.",
    "w_d": "But follow the coins. The money went from the maker, to Alex, and right back to the maker.",
    "w_e": "Lending to your customers is an old business tool, and in small amounts it is perfectly normal.",
    "w_f": "The question is how big the loop is. If half of all orders are paid by the maker's own money, only half of the demand is real, outside demand.",
    "w_g": "From the outside, nobody can see the size of that loop. That is the third big argument.",

    # ------------------------------------------------------------ 6  question four: who gets hurt
    "i_a": "Question four. If the bakers fail, who gets hurt?",
    "i_b": "Picture a town stock market, where seven bakeries make up thirty five percent of the whole market. That is close to the real number for the biggest tech stocks.",
    "i_c": "If those seven fall thirty percent, the whole market falls ten and a half percent, even if every other business is fine.",
    "i_d": "And falling is easier than climbing. After a fifty percent fall, you need a one hundred percent gain just to get back to where you started.",
    "i_e": "After the dot-com crash, the Nasdaq fell seventy eight percent. Getting back to even took about fifteen years.",
    "i_f": "Many people's retirement savings sit in funds that hold exactly these seven. So this is not only a tech story.",

    # ------------------------------------------------------------ 7  history's test
    "f_a": "History gives us one test. In the late nineteen nineties, telecom companies buried fiber optic cable across the world.",
    "f_b": "Many of them went broke, and a lot of that cable sat unused for years.",
    "f_c": "But the cable did not rot. Fiber lasts for decades, so it could wait for demand to catch up. Run the oven math with a twenty five year life, and the yearly hurdle is only eleven thousand.",
    "f_d": "A chip is not like fiber. A chip loses value while it waits. That is the bear's best argument.",
    "f_e": "The bull has a reply. Chips get reused for newer jobs, so they last longer than we think. Stretch the life from four years to six, and the hurdle drops by twenty seven percent.",

    # ------------------------------------------------------------ 8  what you must believe
    "c_a": "So what would you have to believe, for this to work?",
    "c_b": "Say the oven earns a fifty percent profit margin. Then a six year oven needs forty six thousand dollars of sales a year. A three year oven needs eighty thousand.",
    "c_c": "Change two things, a shorter life and thinner margins, and the sales needed are two and a half times higher.",
    "c_d": "Every boom looks like a build-out while it is growing, and looks like a bubble to someone.",
    "c_e": "The difference is whether the money arrives before the equipment wears out.",
    "c_f": "So here is the question. Which one breaks first? The oven's life, the power line, or the money behind the orders? Pick one, and make your case in the comments.",
}

NARRATION["short"] = {
    "sh_a": "This oven cost one hundred thousand dollars, and the baker borrowed every cent.",
    "sh_b": "To pay the loan back, the oven has to keep baking. Every year it works, it fills this jar.",
    "sh_c": "If the oven lasts six years, he needs about twenty three thousand dollars a year. Easy.",
    "sh_d": "But if it breaks in year three, the jar is only half full. Now he needs forty thousand a year. Same oven. Seventy five percent more pressure.",
    "sh_e": "Big tech is making this exact bet right now, with chips instead of ovens. Meta alone plans up to one hundred and forty five billion dollars this year.",
    "sh_f": "Their profits look healthy if those chips last about six years. Some investors think it is closer to three.",
    "sh_g": "So which is it? Six years, or three? Tell me in the comments.",
}
