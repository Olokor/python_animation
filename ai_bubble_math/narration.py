"""narration.py - spoken lines for "The Math of the AI Bubble" (MindScope). ASCII only.

A business-and-economics story told through four numbers. Written from verified sources
and original arithmetic, not from any transcript. No sponsors, no subscribe lines, no
teasers. Numbers are written as words so the voice reads them correctly.
"""

NARRATION = {}

NARRATION["long"] = {
    # 1 - hook
    "b1_a": "Meta spent thirty nine billion dollars on capital equipment in twenty twenty four. Seventy two billion in twenty twenty five.",
    "b1_b": "For twenty twenty six, it guided to as much as one hundred and forty five billion. Spending nearly doubled, twice, in two years.",
    "b1_c": "Microsoft spent thirty seven and a half billion dollars in a single quarter. That is about four hundred million dollars a day, every day.",
    "b1_d": "Is that a bubble, or the early part of a build-out? Four numbers decide it, and none of them is the share price. Let us do the math.",

    # 2 - chip life
    "b2_a": "Start with what the money buys. About two thirds of Microsoft's quarter went to chips and servers, not buildings. That is roughly a hundred billion dollars a year of equipment.",
    "b2_b": "A building can last decades. A chip cannot. And how long a chip lasts decides how much revenue it has to earn.",
    "b2_c": "Here is the rule. Spend C dollars on equipment that lasts L years, with a cost of money of r, and the yearly charge is C times r, divided by one minus the quantity one plus r, to the power of minus L.",
    "b2_d": "Use a ten percent cost of money. For every hundred billion dollars of chips, a six year life means twenty three billion a year just to break even. Four years means thirty one and a half. Three years, forty.",
    "b2_e": "Same chips. Same price. Cut the life in half, and the hurdle rises by seventy five percent.",

    # 3 - accounting vs cash
    "b3_a": "Now watch what accountants do with that life. They spread the cost evenly. Over four years, a hundred billion dollars is twenty five billion a year of expense. Over six years, under seventeen.",
    "b3_b": "The cash did not change. The chips cost what they cost. But reported profit rises by about eight billion dollars a year. On paper, the same purchase looks better.",
    "b3_c": "Investor Michael Burry argues the industry's lives are too long. He estimates depreciation will be understated by one hundred and seventy six billion dollars between twenty twenty six and twenty twenty eight.",
    "b3_d": "The record is mixed. Alphabet stretched some servers from four years to six in twenty twenty three. Amazon shortened some from six years to five in twenty twenty five. And Nvidia and CoreWeave defend lives of four to six years. Everyone is arguing about the same variable, L.",

    # 4 - power
    "b4_a": "Chips need electricity. The Texas grid operator, ERCOT, set a demand record of eighty five and a half gigawatts in twenty twenty three. This July, it reached ninety one point one.",
    "b4_b": "Meanwhile, it is tracking more than four hundred and thirty eight gigawatts of requests to connect large users, mostly data centers. That is almost five times the record.",
    "b4_c": "But a request is not a building. Developers file in several places, and many projects never get built. So ask a better question. What share of the queue has to be real to double the grid? Nineteen and a half percent. About one request in five.",
    "b4_d": "Virginia shows the other side. Dominion has set dates for twenty five gigawatts of new data centers through twenty thirty one. For another forty five, it has not yet offered dates.",
    "b4_e": "The bull says, even if only a fifth is real, demand is enormous. The bear says, the wires, transformers and turbines cannot arrive that fast. Both can be right about the same number.",

    # 5 - waiting costs money
    "b5_a": "Here is where power and chip life collide. A chip loses value while it waits for a connection.",
    "b5_b": "Suppose, as an illustration, that a chip loses half its value every two years. Wait one year, and it has lost twenty nine percent. Two years, fifty. Three years, sixty five.",
    "b5_c": "In twenty twenty four, Dominion told developers that large connections could take four to seven years. A long wait multiplies the problem, because the clock runs on the most expensive part of the project.",
    "b5_d": "That is a reason to line up the power before the chips arrive. A chip's useful life starts when it is plugged in, not when it is bought.",

    # 6 - who pays
    "b6_a": "Now the third number. Who is paying? Picture a supplier that invests a dollar in a customer, and the customer spends that dollar on the supplier's chips.",
    "b6_b": "The supplier books a dollar of sales. But that dollar began with the supplier. Count only money that comes from outside the loop, and demand looks smaller than the sales.",
    "b6_c": "Let f be the share of orders funded by the supplier's own capital. Outside demand is one minus f. At zero, all of it is external. At one half, only half is.",
    "b6_d": "Vendor financing is an old tool, and in small doses it is ordinary business. The question is how big f really is. From outside the companies, nobody can see it exactly.",

    # 7 - the index
    "b7_a": "Why does this matter beyond tech? Because of the index. By one count, the seven biggest stocks reached thirty five percent of the S and P five hundred in June twenty twenty six, the highest share since the index began.",
    "b7_b": "Do the arithmetic. Say those seven fall thirty percent while everything else stays flat. The index falls ten and a half percent. If they fall fifty percent, seventeen and a half.",
    "b7_c": "And losses are not symmetric. To recover from a loss, you need a gain of one divided by one minus the loss, minus one. A ten percent loss needs eleven percent back. A fifty percent loss needs one hundred.",
    "b7_d": "After the dot-com crash, the Nasdaq fell seventy eight percent. Getting back to even needed a gain of three hundred and fifty five percent, and took about fifteen years.",

    # 8 - fiber vs chips
    "b8_a": "History offers a test. In the late nineteen nineties, telecom companies buried fiber optic cable, and for years much of that capacity went unused.",
    "b8_b": "But fiber lasts decades. Run the same formula with a twenty five year life, and a hundred billion dollars needs only eleven billion a year. Chips on a four year life need thirty one and a half. Almost three times the hurdle.",
    "b8_c": "That is the bear's best argument. A bad fiber bet could wait for demand to catch up. A bad chip bet loses value while it waits.",
    "b8_d": "The bull's reply is testable too. If chips are reused for newer work, their effective life is longer, and the hurdle falls.",

    # 9 - what you must believe
    "b9_a": "So what must you believe? Take a hundred billion dollars of chips and a ten percent cost of money. Assume, as an illustration, that running them earns a fifty percent margin before the capital charge.",
    "b9_b": "Then revenue has to reach forty six billion a year if the chips last six years. Sixty three billion at four years. Eighty billion at three.",
    "b9_c": "Microsoft's current pace is roughly a hundred billion dollars a year on chips. Whether the revenue arrives depends on three things. How long chips last. Whether power arrives on time. And whether customers are paying with their own money.",
    "b9_d": "Move any one of them, and the break-even moves a lot. Move two, and it moves a lot more.",

    # 10 - close
    "b10_a": "Every boom looks like a build-out while it is growing, and looks like a bubble to someone.",
    "b10_b": "What separates them is not the size of the spending. It is whether the revenue arrives before the equipment wears out.",
    "b10_c": "So here is the question. Which number breaks first? Chip life, power, or who is paying for demand? Pick one, and make your case in the comments.",
}

NARRATION["short"] = {
    "sh_a": "A hundred billion dollars of chips. Do they last six years, or three?",
    "sh_b": "It sounds like a boring accounting choice. It is not.",
    "sh_c": "With a six year life, those chips must earn about twenty three billion dollars a year, just to break even.",
    "sh_d": "With a three year life, forty billion. Same chips, same price. A seventy five percent higher hurdle.",
    "sh_e": "Meta plans up to one hundred and forty five billion this year. Microsoft spent thirty seven and a half billion in one quarter. All of it rides on that one number.",
    "sh_f": "Some investors say the industry's lives are too long. Chipmakers say four to six years is fair.",
    "sh_g": "So who is right? Six years, or three? Pick one, and say why.",
}
