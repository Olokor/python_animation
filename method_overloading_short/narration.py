"""narration.py - spoken lines for the Method Overloading short (about 2 minutes). ASCII only."""

NARRATION = {}

NARRATION["mo"] = {
    "a_a": "Method overloading means one method name with many versions. Same name, different parameters, different behavior.",
    "a_b": "Java has it built in. Python does not. Here is how each language handles it.",

    "a_c": "In Java, you just write the methods. Three methods, all named add, each with different parameters.",
    "a_d": "Call add with two ints, and Java runs the first. Two doubles, the second. Three ints, the third. The compiler decides, before the program even runs.",
    "a_p": "You have used this already. System dot out dot println is overloaded. It accepts an int, a string, a boolean, and many more types.",

    "a_e": "One rule to remember. Overloads must differ in their parameters. Changing only the return type is not enough.",
    "a_f": "Write two add methods with the same parameters, and Java refuses to compile. The method is already defined.",

    "a_g": "Python has no overloading. Define add twice, and the second definition quietly replaces the first.",
    "a_h": "So calling add with two numbers crashes, with a type error. Python only remembers the last add.",

    "a_r": "Even Python's own range works with one, two, or three arguments. It simply handles the cases itself. You can too, in three ways.",
    "a_i": "Fix number one. Default arguments. Give the extra parameter a default value, and one function handles both calls.",
    "a_j": "Fix number two. Star args. Accept any number of arguments, and add them all up.",
    "a_k": "Fix number three. Single dispatch. Python picks the version by the type of the first argument. An int goes one way, a string goes another.",

    "a_l": "So the difference is who chooses. In Java, the compiler chooses, from the parameter list, before the program runs.",
    "a_m": "In Python, you choose, with defaults, star args, or single dispatch, while the program runs. Which one feels cleaner to you? Tell me in the comments.",
}
