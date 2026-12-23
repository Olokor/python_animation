"""narration.py - spoken lines for the Operator Overloading short (about 2 minutes). ASCII only."""

NARRATION = {}

NARRATION["op"] = {
    "b_a": "Why can you add two numbers, two strings, even two lists, but not two of your own objects? That is operator overloading.",
    "b_b": "It means giving an operator like plus, equals, or less than a new meaning for your own classes. Python lets you. Java mostly does not.",

    "b_c": "Even in Python, plus already means different things. Two numbers get added. Two strings get joined. Two lists get merged.",

    "b_d": "Here is the trick. When you write a plus b, Python quietly calls a dot dunder add, passing b. Dunder just means double underscore.",
    "b_e": "So give your class a dunder add method, and plus works on it. Here, Vec one two plus Vec three one gives Vec four three.",
    "b_f": "Same idea for times. Dunder mul lets you scale a vector. Vec one two times three gives Vec three six.",

    "b_g": "A classic trap is equals. Without dunder E Q, two vectors with the same numbers are not equal, because Python compares identity.",
    "b_h": "Add dunder E Q, and now they match. There are many more. Dunder str for printing, dunder len for length, dunder L T for less than.",

    "b_i": "Java is different. Write a plus b on your own objects, and the compiler refuses. Bad operand types for binary operator plus.",
    "b_j": "The only built in exception is string plus string. Everything else uses named methods.",

    "b_k": "Java's own big numbers show it. Big integer uses a dot add b, not plus. And equals compares references, so you override the equals method instead.",
    "b_l": "The designers left it out on purpose, so code means exactly what it looks like.",

    "b_m": "So Python gives you power. Dunder methods let your objects use plus, equals, and more.",
    "b_n": "Java gives you clarity. Plus always means the same thing. Which do you prefer? More power, or more clarity? Tell me in the comments.",
}
