"""scenes.py - "Method Overloading: Java vs Python" (9:16, about 2 minutes). No promotions."""
from common import *  # noqa: F401,F403


class MA1Hook(CAScene):
    NARR = "mo"
    CAPTIONS = True

    def construct(self):
        head_t = head("Method overloading", "JAVA vs PYTHON")
        name = T("add", 100, C_AMBER, font=MONO, weight=BOLD).move_to(UP * 3.6)
        rows = [console_row("add(1, 2)", "adds ints", 1.6, cs=30, rs=26),
                console_row("add(1.5, 2.5)", "adds decimals", 0.5, cs=30, rs=26),
                console_row("add(1, 2, 3)", "adds three", -0.6, cs=30, rs=26)]
        same = T("same name, different parameters", 28, MUTED).move_to(DOWN * 1.9)
        j = VGroup(chip("JAVA", JV, size=28), tick(ORIGIN, 0.35)).arrange(RIGHT, buff=0.5).move_to(LEFT * 2.0 + UP * 1.2)
        p = VGroup(chip("PYTHON", PY, size=28), crossmark(ORIGIN, 0.3)).arrange(RIGHT, buff=0.5).move_to(RIGHT * 2.1 + UP * 1.2)

        self.say("a_a")
        self.span(0.0, 0.15, FadeIn(head_t))
        self.span(0.15, 0.4, FadeIn(name, scale=0.8))
        self.span(0.45, 0.9, LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.5))
        self.at(0.92)
        self.play(FadeIn(same), run_time=0.4)

        self.say("a_b")
        self.play(*[FadeOut(r) for r in rows], FadeOut(same), run_time=0.4)
        self.span(0.1, 0.5, FadeIn(j, shift=UP * 0.2))
        self.span(0.55, 0.95, FadeIn(p, shift=UP * 0.2))
        self.finish_line(0.4)
        self.clear_out()


class MA2JavaOverloads(CAScene):
    NARR = "mo"
    CAPTIONS = True

    def construct(self):
        head_t = head("Method overloading", "JAVA")
        code = "int    add(int a, int b)\ndouble add(double a, double b)\nint    add(int a, int b, int c)"
        card = code_card(code, font_size=24, title="Calc.java", min_width=8.2)
        fit(card, max_w=8.4)
        card.move_to(UP * 3.6)
        tag = chip("same name, different parameters", JV, size=22).next_to(card, DOWN, buff=0.3)
        panel_c = panel(8.2, 3.0).move_to(DOWN * 0.3)
        rows = [console_row("add(2, 3)", "5", 0.5), console_row("add(2.5, 1.5)", "4.0", -0.3),
                console_row("add(1, 2, 3)", "6", -1.1)]
        rule = chip("chosen by the compiler, before it runs", C_GREEN, size=22).move_to(DOWN * 2.5)
        pcard = panel(8.2, 3.0).move_to(DOWN * 0.3)
        prows = [console_row('println(42)', "42", 0.5, rs=34), console_row('println("hi")', "hi", -0.3, rs=34),
                 console_row("println(true)", "true", -1.1, rs=34)]
        lib = chip("overloaded in the standard library", C_CYAN, size=22).move_to(DOWN * 2.5)

        self.say("a_c")
        self.span(0.0, 0.15, FadeIn(head_t))
        self.span(0.1, 0.5, FadeIn(card))
        self.span(0.55, 0.95, FadeIn(tag, shift=UP * 0.2))

        self.say("a_d")
        self.span(0.0, 0.1, FadeIn(panel_c))
        prev = None
        for i, (a, b) in enumerate([(0.1, 0.32), (0.36, 0.58), (0.62, 0.84)]):
            hl = card.block.highlight(i, i, C_GREEN, 0.28)
            anims = [FadeIn(hl), FadeIn(rows[i], shift=RIGHT * 0.2)]
            if prev is not None:
                anims.append(FadeOut(prev))
            self.span(a, b, *anims)
            prev = hl
        self.span(0.88, 0.98, FadeIn(rule))

        self.say("a_p")
        self.play(FadeOut(panel_c), FadeOut(prev), FadeOut(rule), FadeOut(tag), *[FadeOut(r) for r in rows],
                  run_time=0.4)
        self.span(0.0, 0.15, FadeIn(pcard))
        self.span(0.15, 0.75, LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in prows], lag_ratio=0.5))
        self.span(0.8, 0.95, FadeIn(lib))
        self.finish_line(0.4)
        self.clear_out()


class MA3JavaRule(CAScene):
    NARR = "mo"
    CAPTIONS = True

    def construct(self):
        head_t = head("The overloading rule", "JAVA")
        code = "int    add(int a, int b)\ndouble add(int a, int b)"
        card = code_card(code, font_size=26, title="Calc.java", min_width=8.2)
        fit(card, max_w=8.4)
        card.move_to(UP * 3.5)
        ok = VGroup(tick(ORIGIN, 0.25), T("different parameters", 28, INK)).arrange(RIGHT, buff=0.4)
        bad = VGroup(crossmark(ORIGIN, 0.22), T("only the return type", 28, INK)).arrange(RIGHT, buff=0.4)
        both = VGroup(ok, bad).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(UP * 0.8)
        err_panel = panel(8.2, 2.0, stroke=C_RED, sw=3).move_to(DOWN * 1.2)
        e1 = T("error: method add(int,int) is", 26, C_RED, font=MONO, weight=BOLD)
        e2 = T("already defined in class Calc", 26, C_RED, font=MONO, weight=BOLD)
        err = VGroup(e1, e2).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(err_panel)

        self.say("a_e")
        self.span(0.0, 0.15, FadeIn(head_t))
        self.span(0.15, 0.45, FadeIn(card))
        self.span(0.5, 0.7, FadeIn(ok, shift=UP * 0.2))
        self.span(0.75, 0.95, FadeIn(bad, shift=UP * 0.2))

        self.say("a_f")
        self.span(0.0, 0.2, FadeIn(card.block.highlight(1, 1, C_RED, 0.3)))
        self.span(0.3, 0.9, FadeIn(err_panel), FadeIn(err))
        self.finish_line(0.4)
        self.clear_out()


class MA4PythonReplace(CAScene):
    NARR = "mo"
    CAPTIONS = True

    def construct(self):
        head_t = head("No method overloading", "PYTHON")
        code = "def add(a, b):\n    return a + b\n\ndef add(a, b, c):\n    return a + b + c"
        card = code_card(code, font_size=24, title="calc.py", min_width=8.2)
        fit(card, max_w=8.4)
        card.move_to(UP * 3.2)
        gone = chip("replaced!", C_RED, size=22).next_to(card, UP, buff=0.15).align_to(card, RIGHT)
        err_panel = panel(8.2, 2.3, stroke=C_RED, sw=3).move_to(DOWN * 0.5)
        e0 = T("add(2, 3)", 28, INK, font=MONO)
        e1 = T("TypeError: add() missing 1", 24, C_RED, font=MONO, weight=BOLD)
        e2 = T("required positional argument: 'c'", 24, C_RED, font=MONO, weight=BOLD)
        err = VGroup(e0, e1, e2).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        err.move_to(err_panel).align_to(err_panel.get_left() + RIGHT * 0.4, LEFT)

        self.say("a_g")
        self.span(0.0, 0.15, FadeIn(head_t))
        self.span(0.15, 0.55, FadeIn(card))
        self.span(0.6, 0.9, FadeIn(card.block.highlight(3, 4, C_AMBER, 0.2)))
        self.at(0.92)
        self.play(card.block.line_group(0, 1).animate.set_opacity(0.3), FadeIn(gone), run_time=0.4)

        self.say("a_h")
        self.span(0.1, 0.45, FadeIn(err_panel), FadeIn(e0))
        self.span(0.5, 0.9, FadeIn(e1), FadeIn(e2))
        self.finish_line(0.4)
        self.clear_out()


class MA5PythonFixes(CAScene):
    NARR = "mo"
    CAPTIONS = True

    def construct(self):
        head_t = head("Three Python fixes", "PYTHON")
        rng_panel = panel(8.2, 3.0).move_to(UP * 1.6)
        rng_rows = [console_row("range(5)", "0 to 4", 2.5, cs=28, rs=26),
                    console_row("range(1, 5)", "1 to 4", 1.6, cs=28, rs=26),
                    console_row("range(1, 10, 2)", "1, 3, 5, 7, 9", 0.7, cs=28, rs=26)]
        one = chip("FIX 1", C_GREEN, size=24)
        two = chip("FIX 2", ACCENT, size=24)
        three = chip("FIX 3", C_VIOLET, size=24)
        for c in (one, two, three):
            c.move_to([-FW / 2 + 0.45 + c.width / 2, 5.0, 0])

        def card_of(code, title="calc.py", fs=24):
            c = code_card(code, font_size=fs, title=title, min_width=8.2)
            fit(c, max_w=8.4, max_h=5.2)
            return c.move_to(UP * 2.0)

        c1 = card_of("def add(a, b, c=0):\n    return a + b + c\n\nadd(2, 3)      # 5\nadd(1, 2, 3)   # 6")
        c2 = card_of("def add(*nums):\n    return sum(nums)\n\nadd(1, 2)         # 3\nadd(1, 2, 3, 4)   # 10")
        c3 = card_of("from functools import singledispatch\n\n@singledispatch\ndef show(x): return \"other\"\n\n"
                     "@show.register(int)\ndef _(x): return \"int\"\n\n@show.register(str)\ndef _(x): return \"str\"\n\n"
                     "show(5)      # int\nshow(\"hi\")   # str", fs=22)
        c3.move_to(UP * 1.4)
        lab1 = chip("default arguments", C_GREEN, size=26).move_to(DOWN * 1.6)
        lab2 = chip("any number of arguments", ACCENT, size=26).move_to(DOWN * 1.6)
        lab3 = chip("picks by the type of the first argument", C_VIOLET, size=22).move_to(DOWN * 2.2)

        self.say("a_r")
        self.span(0.0, 0.15, FadeIn(head_t))
        self.span(0.1, 0.25, FadeIn(rng_panel))
        self.span(0.25, 0.8, LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rng_rows], lag_ratio=0.6))

        self.say("a_i")
        self.play(FadeOut(rng_panel), *[FadeOut(r) for r in rng_rows], run_time=0.4)
        self.span(0.0, 0.25, FadeIn(one), FadeIn(c1))
        self.span(0.5, 0.9, FadeIn(lab1, shift=UP * 0.2))

        self.say("a_j")
        self.play(FadeOut(c1), FadeOut(one), FadeOut(lab1), run_time=0.35)
        self.span(0.0, 0.25, FadeIn(two), FadeIn(c2))
        self.span(0.5, 0.9, FadeIn(lab2, shift=UP * 0.2))

        self.say("a_k")
        self.play(FadeOut(c2), FadeOut(two), FadeOut(lab2), run_time=0.35)
        self.span(0.0, 0.2, FadeIn(three), FadeIn(c3))
        self.span(0.5, 0.9, FadeIn(lab3, shift=UP * 0.2))
        self.finish_line(0.4)
        self.clear_out()


class MA6Recap(CAScene):
    NARR = "mo"
    CAPTIONS = True

    def construct(self):
        head_t = head("Who chooses?", "RECAP")

        def box(title, color, lines, y):
            p = panel(8.2, 2.7, stroke=color, sw=3).move_to([0, y, 0])
            t = T(title, 36, color, weight=BOLD)
            ls = VGroup(*[T(l, 26, INK) for l in lines])
            g = VGroup(t, ls.arrange(DOWN, aligned_edge=LEFT, buff=0.14)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
            fit(g, max_w=7.6)
            g.move_to(p)
            return VGroup(p, g)

        jb = box("JAVA", JV, ["chosen by the compiler", "from the parameter list", "before the program runs"], 3.0)
        pb = box("PYTHON", PY, ["chosen by your code", "defaults, *args, singledispatch", "while the program runs"], -0.2)
        q = T("Which feels cleaner to you?", 44, C_AMBER, weight=BOLD)
        fit(q, max_w=FW - 0.8)
        q.move_to(DOWN * 2.3)

        self.say("a_l")
        self.span(0.0, 0.15, FadeIn(head_t))
        self.span(0.2, 0.6, FadeIn(jb, shift=UP * 0.2))

        self.say("a_m")
        self.span(0.05, 0.4, FadeIn(pb, shift=UP * 0.2))
        self.span(0.7, 0.95, FadeIn(q, scale=0.9))
        self.finish_line(0.8)
