"""
narration.py
All voice-over text, split into beats. Each beat is one synthesized clip, and
the animation for that beat is timed from the real clip duration.

Plain ASCII only. Numbers that must be spoken a certain way are written out.

Each section: key -> (title, deadline_seconds, [beats]).
"deadline" is the cumulative time at which the section must end (the scene
pads with a quiet visual hold if the narration finishes early).
"""

# ----------------------------------------------------------------------------
# Landscape edition: 480 seconds
# ----------------------------------------------------------------------------
LANDSCAPE = [
    ("s01", "The hook", 33.0, [
        "The bank was crowded because people needed money.",
        "Send this sentence to ChatGPT, and it does not see words the way you do. "
        "So how can a computer turn these words into mathematical operations, and still work out what they mean?",
        "Is this bank a building full of money, or the side of a river? "
        "By the end of this video, you will know how a Transformer decides.",
        "Welcome to Transformers and Attention, explained with animations.",
    ]),
    ("s02", "What happens to text?", 73.0, [
        "A language model does not read like a person. It pushes text through a pipeline of computations.",
        "Step one is tokenization. A tokenizer cuts the cat sat on the mat into tokens. "
        "Real tokenizers depend on their vocabulary, so one word may become several tokens, "
        "or a token may be only part of a word.",
        "Each token then gets an ID. These example numbers are not real ChatGPT vocabulary IDs. "
        "An ID is only a lookup index, not a measurement, "
        "so ID two thousand forty three is not more meaningful than ID seventeen.",
    ]),
    ("s03", "Embeddings: turning tokens into vectors", 113.0, [
        "Token IDs are not enough for a neural network, so the model looks up an embedding for each token.",
        "An embedding is a vector, a list of numbers. In this simplified example, "
        "cat becomes four numbers, and mat becomes a different four.",
        "Real models use hundreds or thousands of numbers per token, and no single number has a simple human meaning. "
        "The meaning lives in the pattern across all of them, learned during training.",
        "Note that the embedding for bank is the same in every sentence. "
        "Attention will turn it into a contextual representation that depends on the surrounding words.",
    ]),
    ("s04", "Position matters", 145.0, [
        "Order matters. The dog chased the boy, and the boy chased the dog, "
        "use the same words, but they mean different things.",
        "A Transformer looks at all tokens at once, so it needs position information added.",
        "Different Transformers encode position in different ways. "
        "Some add position vectors, and some rotate vectors by position. "
        "The idea is the same: each token vector receives a signal about where it sits in the sequence.",
    ]),
    ("s05", "Self-attention: words influence one another", 227.0, [
        "Now the centerpiece: self-attention. In the sentence, the animal did not cross the street "
        "because it was tired, what does it refer to?",
        "You know it means the animal. A model has no hand-written pronoun rule. "
        "Attention computes data-dependent relationships between tokens.",
        "Every token produces three vectors. A query: what this token is looking for. "
        "A key: what it offers for matching. And a value: the information it contributes.",
        "Compare the query for it with every key. Each dot product gives a score. "
        "Bigger scores mean stronger matches, shown as thicker lines.",
        "Here is the formula: attention of Q, K, V equals softmax of Q K transpose over root d k, times V.",
        "Step one, compare queries with keys. Step two, divide by the square root of the key dimension, "
        "which keeps scores from growing too large. Step three, softmax turns scores into weights that sum to one. "
        "Step four, the weights blend the value vectors.",
        "Here, scores of two, one, and point one become weights of about point six six, "
        "point two four, and point one. Weight each value, add them up, and you get the new representation of it.",
    ]),
    ("s06", "The attention heatmap", 267.0, [
        "Now let's see attention as a heatmap. For the cat chased the ball, each row is a token deciding "
        "where to look, and each column is a token it can look at.",
        "Brighter cells mean larger attention weights, and each row sums to one.",
        "This one is causal, like a decoder-only language model. A token cannot look at future positions, "
        "so the upper triangle is masked.",
        "Remember, this is one head in one layer, an illustration. It is not a complete map of what a model "
        "understands, and real patterns vary by head, layer, and prompt.",
    ]),
    ("s07", "Multi-head attention and Transformer blocks", 321.0, [
        "One head is not enough, so multi-head attention runs several attention computations in parallel.",
        "In this illustration, one head favors nearby tokens, one links a repeated word, and one follows a "
        "longer-range relationship. These are illustrative behaviors, not guaranteed roles for real heads.",
        "The head outputs are concatenated and passed through an output projection.",
        "That attention sublayer sits inside a Transformer block. A residual connection adds the input back "
        "to the output, and layer normalization steadies the values. Then a feed-forward network transforms "
        "each token's representation on its own, followed by a second residual connection and normalization.",
        "Real implementations may arrange normalization differently. Stack many blocks, "
        "and the representations are refined again and again.",
    ]),
    ("s08", "From representations to the next token", 376.0, [
        "Now, how does the model choose the next token? Take the prompt, the capital of France is.",
        "The representation at the final position goes through an output projection that produces one score "
        "for every token in the vocabulary. These scores are called logits.",
        "Here are four illustrative candidates. Paris gets a high score, London and Berlin get lower scores, "
        "and banana gets a very low one.",
        "Softmax turns logits into probabilities. Generation can add decoding choices, "
        "such as temperature, top-k, or top-p sampling.",
        "Suppose we pick Paris. It is appended to the prompt, and the longer sequence runs through the model again.",
        "Note that a language model predicts tokens. A product like ChatGPT adds more systems around the Transformer.",
    ]),
    ("s09", "Putting everything together", 444.0, [
        "Let's put everything together, following one sentence through the whole pipeline.",
        "Text is split into tokens. Tokens become embeddings, with positional information added. "
        "Self-attention and multi-head attention mix information between positions. "
        "Feed-forward layers refine each position. Finally, the output layer scores the next token.",
        "Keep five things apart. Token IDs are lookup indices. Embeddings are vectors. "
        "Attention weights say how much one token draws from another. "
        "Contextual representations are the refined vectors. "
        "Output probabilities are a distribution over next tokens.",
        "Tokens give the model pieces to process.",
        "Embeddings turn those pieces into vectors.",
        "Attention lets each position combine information from other positions.",
        "Transformer layers repeatedly refine those representations.",
        "And the output layer produces scores used to predict the next token.",
    ]),
    ("s10", "Closing", 480.0, [
        "Back to where we started: the bank was crowded because people needed money.",
        "ChatGPT does not read text the way you do. It transforms text into numbers, "
        "uses learned neural-network operations to build contextual representations, "
        "and predicts what token should come next.",
        "Real models are far larger, but the core ideas are the same.",
        "Now you know how Transformers process text. Subscribe for more AI, Python, and machine learning animations.",
    ]),
]

# ----------------------------------------------------------------------------
# Portrait edition: 120 seconds
# ----------------------------------------------------------------------------
PORTRAIT = [
    ("p1", "Hook", 10.0, [
        "How does ChatGPT turn words into mathematics? "
        "The secret is a neural network architecture called the Transformer.",
    ]),
    ("p2", "Tokens and embeddings", 28.0, [
        "First, text is split into tokens, small pieces of words, not always whole words.",
        "Each token gets an ID, a lookup number.",
        "Then every ID becomes an embedding, a vector of numbers the network can compute with.",
    ]),
    ("p3", "Self-attention", 62.0, [
        "Now the key idea. In this sentence, what does it refer to? "
        "Self-attention lets each token look at every other token.",
        "Each token makes a query, a key, and a value. "
        "The query for it is compared with every key, giving scores.",
        "Softmax turns scores into weights. Here, animal matters most.",
        "Self-attention calculates how information from different tokens can contribute "
        "to each token's updated representation.",
    ]),
    ("p4", "The Transformer network", 86.0, [
        "A Transformer stacks blocks. Each block runs multi-head attention, adds a residual connection, "
        "normalizes, and passes everything through a feed-forward network.",
        "The same block repeats many times. Block after block, the model repeatedly refines contextual representations.",
    ]),
    ("p5", "Next-token prediction", 98.0, [
        "Finally, the model scores every possible next token. "
        "After the capital of France is, Paris scores highest, so it comes next.",
    ]),
    ("p6", "Call to action", 120.0, [
        "That is the core idea: text becomes tokens, tokens become vectors, "
        "attention combines context, and the model predicts what comes next.",
        "Want the full eight-minute breakdown, with the formulas and neural network animations? "
        "Watch it on YouTube. Search for Transformers and Attention Explained With Animations on my channel.",
    ]),
]


def word_count(sections):
    return sum(len(b.split()) for _, _, _, beats in sections for b in beats)


def is_ascii(sections):
    return all(all(ord(c) < 128 for c in b) for _, _, _, beats in sections for b in beats)


if __name__ == "__main__":
    for name, secs in (("landscape", LANDSCAPE), ("portrait", PORTRAIT)):
        print(name, "words:", word_count(secs), "ascii:", is_ascii(secs))
        prev = 0.0
        for key, title, deadline, beats in secs:
            w = sum(len(b.split()) for b in beats)
            print("  %-4s %-45s %6.1fs budget  %4d words  (~%.0fs speech at 2.7 wps)" % (key, title, deadline - prev, w, w / 2.7))
            prev = deadline