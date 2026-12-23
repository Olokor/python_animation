"""narration.py - every spoken line for "The Careful Bet" (MindScope). ASCII only.

Written from scratch from verified sources (see README fact-check table), not from
the Crayon Capital transcript. No sponsors, no codes, no subscribe lines, no teasers.
Spell things the way the voice should say them (narrate.py adds respellings).
Numbers are written as words so the voice reads them correctly.
"""

NARRATION = {}

NARRATION["long"] = {
    # 1 - cold open
    "c1_a": "On the nineteenth of November, twenty twenty six, shares in a company most people knew for one chatbot began trading on the Nasdaq.",
    "c1_b": "It had raised about eighty one billion dollars, the largest public offering ever recorded.",
    "c1_c": "Five years earlier, it was eleven researchers who had walked out of a famous lab, carrying one worry and one promise.",
    "c1_d": "This is the story of that worry, and the bet it turned into. The wager that the most cautious AI lab might one day be the strongest one.",

    # 2 - the compass
    "c2_a": "Dario Amodei grew up in San Francisco. His father worked leather by hand. His mother managed the building of libraries.",
    "c2_b": "In that house, the question was never only whether something was clever. It was whether it was right.",
    "c2_c": "He loved physics, then moved toward the brain, studying how networks of neurons carry signals. He earned a doctorate at Princeton.",
    "c2_d": "Then his father fell ill, and died. A few years later, medicine found a treatment that might have saved him.",
    "c2_e": "Dario has said the lesson was not that science lacks answers. It was that answers arrive too slowly. So he went hunting for a tool that could search faster than people can.",

    # 3 - learning machines
    "c3_a": "He worked on speech recognition at Baidu, then at Google, and in twenty sixteen he joined OpenAI.",
    "c3_b": "There, researchers were trying a strange recipe. Take a huge pile of text. Hide the next word. Ask the machine to guess. Do it billions of times.",
    "c3_c": "Small machines produced charming nonsense. Bigger ones, given more text and more computing power, began to write, to translate, to reason a little.",
    "c3_d": "Dario was an author of the twenty twenty paper that measured it. Make the model larger, and it improves, in a smooth and predictable way. These scaling laws became the engine of the whole field.",
    "c3_e": "But a fluent answer can be a confidently wrong one. So researchers tried something new. Show people two answers, ask which is better, and train the machine to prefer what people prefer.",
    "c3_f": "It is called reinforcement learning from human feedback. It worked. But it shapes what the machine says, not what happens inside it. And as the machines grew stronger, that gap began to worry people.",

    # 4 - the walkout
    "c4_a": "In twenty twenty, OpenAI released GPT-3, roughly a hundred times larger than the model before it. It could write, translate, and answer questions it had never been taught.",
    "c4_b": "For some, it was a triumph. For Dario and some of his colleagues, it was also a warning. Capability was rising faster than anyone's understanding of it.",
    "c4_c": "At the end of twenty twenty, he left, along with his sister Daniela and other researchers. They wanted safety to sit at the center of the work, not at its edge.",
    "c4_d": "In twenty twenty one they founded Anthropic, as a public benefit corporation, and raised a hundred and twenty four million dollars.",
    "c4_e": "The wager was simple to say and hard to keep. Safety and strength could grow together.",

    # 5 - the constitution
    "c5_a": "Their first big idea had a grand name. Constitutional AI.",
    "c5_b": "Instead of relying only on armies of human raters, write down a set of principles. Then train the machine to critique its own answers against them, and rewrite what falls short.",
    "c5_c": "It made the values explicit, and something you could read and argue about.",
    "c5_d": "But rules are the easy part. Judgment is harder. Early assistants could be so careful that they refused ordinary requests, and no one wants a helper that panics at a chess question.",

    # 6 - the money problem
    "c6_a": "And careful research is expensive. Chips, power, and people, by the billion.",
    "c6_b": "In the spring of twenty twenty two, Anthropic raised five hundred and eighty million dollars, in a round led by Sam Bankman-Fried, the founder of the crypto exchange FTX.",
    "c6_c": "Seven months later, FTX collapsed. In the same month, OpenAI released ChatGPT, and a million people signed up in five days.",
    "c6_d": "Claude arrived in March twenty twenty three, to a quieter welcome. To many people it looked like one more chatbot, a little more polite.",
    "c6_e": "Being the careful one, it seemed, was not enough. It also had to be useful in a way the others were not.",

    # 7 - the opening
    "c7_a": "The opening came from memory. Most chatbots could only hold a few pages in mind before they began to forget the start.",
    "c7_b": "In May twenty twenty three, Anthropic stretched Claude's working memory from about nine thousand tokens to a hundred thousand. Roughly a short novel, read in one go.",
    "c7_c": "A company could hand it a contract, a report, or a whole codebase, and ask what mattered. Businesses noticed.",
    "c7_d": "Amazon said that September it would put in as much as four billion dollars. Google followed with commitments of its own.",
    "c7_e": "In March twenty twenty four came Claude 3, in three sizes. Haiku, small and fast. Sonnet, balanced. Opus, the largest.",
    "c7_f": "On several of the benchmarks Anthropic published, Opus matched or beat the leading rivals. The careful lab was no longer only careful.",

    # 8 - claude code
    "c8_a": "Then an idea arrived from a small team called Labs. What if the machine stopped only answering, and started doing?",
    "c8_b": "In September twenty twenty four, an engineer named Boris Cherny joined it. His first prototype was tiny. A chat window in a terminal that could ask the computer what music was playing, and report back. Colleagues barely noticed.",
    "c8_c": "But the loop was the point. Try something. See what happened. Try again.",
    "c8_d": "Give it the power to read files, edit them, and run tests, and it could work through a whole bug instead of answering once.",
    "c8_e": "Anthropic released it as Claude Code, a research preview in February twenty twenty five.",
    "c8_f": "A year later, its annualized run rate was about two and a half billion dollars. One analyst estimated it already wrote roughly four percent of the code commits made in public on GitHub.",

    # 9 - two lines
    "c9_a": "Success brought new customers. In July twenty twenty five, the Pentagon awarded contracts worth up to two hundred million dollars each to four AI labs. Anthropic was one of them.",
    "c9_b": "The company kept two limits. Its models would not be used for mass surveillance of Americans. And not for weapons that choose and attack targets with no human in the loop.",
    "c9_c": "The Pentagon's position was that how it uses technology within the law is not for a supplier to decide. It asked for use for any lawful purpose.",
    "c9_d": "In February twenty twenty six, when the two sides did not agree, the Defense Department labeled Anthropic a supply chain risk, a label rarely used on an American company, and told the military to phase out Claude.",
    "c9_e": "Anthropic said it would challenge the label in court. It was an expensive place to stand.",

    # 10 - the numbers
    "c10_a": "Yet the numbers kept climbing. On the first of June, twenty twenty six, Anthropic confidentially filed to go public.",
    "c10_b": "It had just raised sixty five billion dollars at a valuation of nine hundred and sixty five billion.",
    "c10_c": "Its annualized revenue run rate, reportedly four billion dollars in the summer of twenty twenty five, was on track to pass fifty billion.",

    # 11 - listing day
    "c11_a": "On the eighteenth of November, shares were priced at eighty three dollars. The next day, trading opened on the Nasdaq under the symbol A N T.",
    "c11_b": "On that first day the company was valued at around one point eight trillion dollars.",
    "c11_c": "A rocky week followed, in a market that was falling anyway. By the end of it, the shares had recovered above their offering price.",
    "c11_d": "Investors split into two camps. Optimists point to companies that now give Claude real work, and would find it hard to swap out.",
    "c11_e": "Skeptics point to the cost of chips, to cheaper rivals, and to how quickly customers can switch.",

    # 12 - close
    "c12_a": "Going public changes the bet. Every limit now has a price that shareholders can see. Every delay has an audience.",
    "c12_b": "The founding promise was that a careful lab could also be the strongest. Whether it can stay careful while being watched every quarter, nobody knows yet.",
    "c12_c": "A promise is easy to keep while it costs nothing. Now it has a price, and the whole world is watching to see what happens next.",
}

NARRATION["short"] = {
    "sh_a": "Five years ago, eleven researchers left a famous AI lab. They had one worry.",
    "sh_b": "The machines were getting stronger faster than anyone understood them.",
    "sh_c": "So they started their own company, with a bet. The safest lab could also become the strongest.",
    "sh_d": "They taught a machine to grade its own answers using a short charter of principles.",
    "sh_e": "They taught it to work like an engineer. Try, test, fix, repeat. That tool grew into billions of dollars a year.",
    "sh_f": "Then came a test. They kept two limits on military use. The Pentagon pushed back, and labeled them a supply chain risk.",
    "sh_g": "They held the line anyway. And in November twenty twenty six, they went public, raising about eighty one billion dollars.",
    "sh_h": "Now the bet gets harder. Can a careful company stay careful when the whole world is watching? What do you think?",
}
