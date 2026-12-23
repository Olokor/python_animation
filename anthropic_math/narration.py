"""narration.py - spoken lines for "The Math Behind the Careful Bet" (MindScope). ASCII only.

A business-and-economics story told through numbers. Written from verified sources, not
from any transcript. No sponsors, no subscribe lines, no teasers. Numbers are written as
words so the voice reads them correctly.
"""

NARRATION = {}

NARRATION["long"] = {
    # 1 - hook
    "m1_a": "On the eighteenth of November, twenty twenty six, a company priced its shares at eighty three dollars.",
    "m1_b": "By the end of its first day of trading, the market valued it at about one point eight trillion dollars.",
    "m1_c": "Five years earlier, it did not exist. Its founders had left a lab because they were worried about the thing they were building.",
    "m1_d": "So here is the question. How does a company built around caution reach a trillion dollar valuation in five years? Let us do the math.",

    # 2 - scaling
    "m2_a": "It starts with one chart. In twenty twenty, a team of researchers, Dario Amodei among them, plotted how a language model's error falls as the model grows.",
    "m2_b": "On an ordinary graph, the curve bends and flattens. But put both axes on a log scale, in powers of ten, and it becomes a straight line.",
    "m2_c": "A straight line on log axes means a power law. The loss is proportional to model size raised to a small negative exponent, about minus zero point zero seven six.",
    "m2_d": "The exponent is small. Make the model ten times bigger, and the loss falls only about sixteen percent. But the fall is smooth, and it is predictable.",
    "m2_e": "Predictable is the magic word. If performance can be forecast before you spend, then spending billions stops looking like a gamble, and starts looking like engineering.",

    # 3 - the gap
    "m3_a": "That same year, GPT-3 arrived with about one hundred and seventy five billion parameters. Roughly a hundred times more than GPT-2.",
    "m3_b": "Capability grew along the curve the scaling laws predicted. Our understanding of what happens inside the models did not.",
    "m3_c": "Sketch both, and you get a widening gap. Capability climbs like a power law. Our ability to explain it creeps along like a straight line.",
    "m3_d": "At the end of that year, Dario, his sister Daniela, and other colleagues left OpenAI to try to close that gap. In twenty twenty one, they founded Anthropic.",

    # 4 - capital
    "m4_a": "Closing the gap costs money, and the money has to scale like the models. Here is what Anthropic raised, on a log chart.",
    "m4_b": "A hundred and twenty four million dollars in twenty twenty one. Five hundred and eighty million in twenty twenty two, in a round led by the founder of the crypto exchange FTX.",
    "m4_c": "Months later, FTX collapsed. Amazon followed in September twenty twenty three, with an investment of up to four billion dollars.",
    "m4_d": "By June twenty twenty six, a single round raised sixty five billion dollars, at a valuation of nine hundred and sixty five billion.",
    "m4_e": "Each step multiplied the last by somewhere between five and sixteen. From the first check to that one, a factor of about five hundred.",

    # 5 - principles
    "m5_a": "Their first big idea attacked a bottleneck. Training with human feedback means people read and rank answers. People are slow and expensive, and they do not scale like chips.",
    "m5_b": "Constitutional AI swaps part of that work for a loop. Write a short list of principles. Let the model draft an answer, critique it against the list, and revise.",
    "m5_c": "Each pass costs a little computing power, not a person's afternoon. Part of the safety work now scales with compute, instead of with headcount.",
    "m5_d": "And because the principles are written down, anyone can read them, and argue with them.",

    # 6 - memory and menu
    "m6_a": "In May twenty twenty three, Claude's working memory jumped from about nine thousand tokens to a hundred thousand. That is eleven times larger, around seventy five thousand words.",
    "m6_b": "A bigger context window changes the unit of work. Instead of a paragraph, a customer can hand over a whole contract, or a codebase.",
    "m6_c": "Then came a menu. In March twenty twenty four, Claude 3 shipped in three sizes. Haiku, small and cheap. Sonnet, balanced. Opus, the most capable.",
    "m6_d": "Three points on one curve. Pay more, get more. Customers could pick the spot that matched their problem.",

    # 7 - the loop
    "m7_a": "Then came a simple change. Stop answering once, and start working in a loop. Try something, run the tests, read the failure, try again.",
    "m7_b": "The math of that loop is quietly powerful. Say one attempt succeeds forty percent of the time. With tests to check each try, five attempts succeed about ninety two percent of the time.",
    "m7_c": "That assumes the attempts are independent, and that the tests can tell right from wrong. Real life is messier. But the shape of the curve is the point.",
    "m7_d": "Anthropic released Claude Code as a research preview in February twenty twenty five. A year later, its annualized run rate was about two and a half billion dollars.",

    # 8 - growth
    "m8_a": "Now look at the revenue. Reportedly, Anthropic's annualized run rate was about four billion dollars in the summer of twenty twenty five, and was on track to pass fifty billion a year later.",
    "m8_b": "That is more than twelve times in about a year. To get there, revenue had to grow roughly twenty three percent every single month.",
    "m8_c": "At that pace, revenue doubles in a little over three months. On a normal chart, it looks like a rocket. On a log chart, it is a steady, steep line.",
    "m8_d": "Exponential growth is a gift, and a trap. Nothing grows twenty three percent a month forever. The question is where the curve bends.",

    # 9 - the price of a rule
    "m9_a": "Success brought a new kind of customer. In July twenty twenty five, the Pentagon awarded contracts worth up to two hundred million dollars each to four AI labs. Anthropic was one of them.",
    "m9_b": "The company kept two limits. No mass surveillance of Americans. And no weapons that choose and attack targets with no human in the loop.",
    "m9_c": "The Pentagon's position was that how it uses technology within the law is not for a supplier to decide. In February twenty twenty six, it labeled Anthropic a supply chain risk, and told the military to phase out Claude.",
    "m9_d": "Now the arithmetic. Two hundred million dollars is about zero point four percent of a fifty billion dollar run rate. The contract was small. What the label signals to other customers is the real risk.",
    "m9_e": "Some call it principle. Others call it positioning. Economists have a name for it: a commitment device. A promise is only believable if breaking it would hurt.",

    # 10 - valuation
    "m10_a": "In June, Anthropic confidentially filed to go public, after raising sixty five billion dollars at a valuation of nine hundred and sixty five billion.",
    "m10_b": "The listing came in November. Trading began on the Nasdaq under the symbol A N T, and by the end of day one, the company was worth around one point eight trillion dollars.",
    "m10_c": "Divide that by a fifty billion dollar run rate, and you get a price of about thirty six times annual revenue.",
    "m10_d": "So what must you believe? If investors eventually pay ten times revenue, then revenue has to reach about one hundred and eighty billion. That is about three and a half times today's pace.",
    "m10_e": "That is the bull case. The bear case is cheaper rivals, the cost of chips, and customers who can switch models in an afternoon.",
    "m10_f": "After a rocky first week in a falling market, the shares recovered above their offering price. Neither camp has won yet.",

    # 11 - close
    "m11_a": "Going public adds a new variable to the equation. Every limit now has a cost that shareholders can see, quarter by quarter.",
    "m11_b": "Picture a balance. On one side, the pressure to grow. On the other, the commitments that slow it down. The founding bet was that the two could support each other.",
    "m11_c": "Whether that holds at one point eight trillion dollars is not something a model can predict. It depends on choices, made under pressure, in public.",
    "m11_d": "A promise is easy to keep while it costs nothing. Now it has a price, and everyone can see the number.",
}

NARRATION["short"] = {
    "sh_a": "Would you risk two hundred million dollars to keep two rules?",
    "sh_b": "That is what Anthropic did. The Pentagon had awarded it a contract worth up to two hundred million.",
    "sh_c": "The rules: no mass surveillance of Americans. And no weapons that fire with no human in the loop.",
    "sh_d": "The Pentagon wanted use for any lawful purpose. When talks failed, it labeled Anthropic a supply chain risk.",
    "sh_e": "Now the math. Two hundred million is zero point four percent of fifty billion in yearly revenue. Tiny.",
    "sh_f": "Then in November, Anthropic went public, at a value near one point eight trillion dollars.",
    "sh_g": "So was it principle, or just very smart branding? Pick one, and tell me why.",
}
