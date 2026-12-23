"""narration.py - every spoken line for the MindScope AlphaGenome 2 videos. ASCII only.

Pure data. Spell things the way the voice should say them (A P I, E T S two).
No promotions: no subscribe lines, no sponsors, no next-video teasers.
Every figure below comes from DeepMind's AlphaGenome 2 post (11 Nov 2026).
"""

NARRATION = {}

NARRATION["long"] = {
    # 1 - the question
    "g1_a": "Inside almost every cell of your body sits a book of about three billion letters.",
    "g1_b": "Your brain cells and your skin cells hold the exact same book. Yet one thinks, and the other keeps the rain out.",
    "g1_c": "How? The answer is not in the letters. It is in the switches. And a new AI from DeepMind has just learned to read them.",

    # 2 - switches and dimmers
    "g2_a": "Think of the genome as one enormous book. Each gene is a sentence, and beside every sentence sits a dimmer switch that decides how brightly it is read.",
    "g2_b": "A brain cell turns some dimmers up. A skin cell turns others up. The sentences are identical. Only the lighting changes.",
    "g2_c": "Same book. Different readers.",

    # 3 - one letter
    "g3_a": "Now change a single letter. Most of the time, nothing happens at all.",
    "g3_b": "But sometimes that letter sits inside a switch, and the dimmer jams. A gene burns too bright, or goes dark.",
    "g3_c": "Many diseases begin like this. One letter, in one kind of cell. And in another kind of cell, the very same change does nothing.",

    # 4 - the impossible lab
    "g4_a": "You could test this in a lab. One letter change, in one kind of cell.",
    "g4_b": "But there are billions of possible single letter changes, and hundreds of kinds of cell. Multiply them, and you get trillions of experiments.",
    "g4_c": "No lab on Earth can run that. So the question becomes: can a machine learn the rules instead?",

    # 5 - teaching a machine
    "g5_a": "Last year, DeepMind released AlphaGenome, a model that predicts what DNA does in fixed tissues and cell lines.",
    "g5_b": "Its successor, Alpha Genome two, works differently. You hand it a stretch of about one million letters, and you name a kind of cell.",
    "g5_c": "It tells you how active the genes there will be, and how open the DNA is. It learned from over one hundred million single cell profiles, from humans and mice.",
    "g5_d": "And it can adapt to a new kind of cell from just a few dozen examples, without being retrained.",

    # 6 - the scoreboard
    "g6_a": "So does it work? Across the board, it found nearly twice as many letter changes that alter gene activity as the best model before it.",
    "g6_b": "In one test on twenty eight kinds of immune cell, it pinned down causal variants thirty percent of the time. The older approach managed sixteen.",
    "g6_c": "And it got the direction right, up or down, forty three percent of the time, against twenty three.",
    "g6_d": "Then it went further. In gut immune cells linked to inflammatory bowel disease, it traced a distant switch that overworks a gene called E T S two, and singled out the guilty letter.",

    # 7 - honest limits
    "g7_a": "Now the careful part. Thirty percent means the model still misses most of them.",
    "g7_b": "It is a research tool. DeepMind says it has not been validated for clinical or diagnostic use. It cannot diagnose you.",
    "g7_c": "What it can do is point a lab at the right cell and the right letter, so one experiment can replace thousands.",

    # 8 - close
    "g8_a": "Sometimes the difference between healthy and unwell is a single letter, in a single kind of cell.",
    "g8_b": "Researchers can already use Alpha Genome two through DeepMind's A P I. Reading the switches has just become a little less impossible.",
    "g8_c": "Same book. Different readers.",
}

NARRATION["short"] = {
    "sg_a": "Your brain and your skin have the exact same DNA. So why are they nothing alike?",
    "sg_b": "Because DNA is a book, and every gene has a dimmer switch. Each cell reads it with different lights on.",
    "sg_c": "Change one letter inside a switch, and a gene can burn too bright. In one cell, but not in another.",
    "sg_d": "DeepMind's Alpha Genome two reads a million letters, takes a cell type, and predicts which switches matter.",
    "sg_e": "It finds nearly twice as many of these letter changes as the best model before it.",
    "sg_f": "Same book. Different readers.",
}
