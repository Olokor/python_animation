"""scenes.py - "Operator Overloading: Python vs Java" (9:16, about 2 minutes). No promotions."""
from common import *  # noqa: F401,F403


def vec_arrow(a, b, color, w=5):
    return Arrow(a, b, buff=0, color=color, stroke_width=w, max_tip_length_to_length_ratio=0.25)


class OP1Hook(CAScene):
    NARR = "op"
    CAPTIONS = True

    def construct(self):
        head_t = head("Operator overloading", "PYTHON vs JAVA")
        syms = VGroup(*[T(s, 90, C_AMBER, font=MONO, weight=BOLD) for s in ("+", "==", "<", "*")])
        syms.arrange(RIGHT, buff=0.6).move_to(UP * 3.2)
        ask = T("your own objects?", 40, INK, weight=BOLD).move_to(UP * 1.2)
        p = VGroup(chip("PYTHON", PY, size=28), tick(ORIGIN, 0.35)).arrange(RIGHT, buff=0.5).move_to(LEFT * 2.1 + DOWN * 0.6)
        j = VGroup(chip("JAVA", JV, size=28), crossmark(ORIGIN, 0.3)).arrange(RIGHT, buff=0.5).move_to(RIGHT * 2.0 + DOWN * 0.6)
        note = T("mostly", 26, MUTED).next_to(j, DOWN, buff=0.3)

        self.say("b_a")
        self.span(0.0, 0.15, FadeIn(head_t))
        self.span(0.15, 0.6, LaggedStart(*[FadeIn(s, scale=0.8) for s in syms], lag_ratio=0.3))
        self.span(0.65, 0.95, FadeIn(ask, shift=UP * 0.2))

        self.say("b_b")
        self.span(0.4, 0.7, FadeIn(p, shift=UP * 0.2))
        self.span(0.75, 0.95, FadeIn(j, shift=UP * 0.2), FadeIn(note))
        self.finish_line(0.4)
        self.clear_out()


class OP2Builtin(CAScene):
    NARR = "op"
    CAPTIONS = True

    def construct(self):
        head_t = head("Plus means many things", "PYTHON")
        pnl = panel(8.2, 4.2).move_to(UP * 1.8)
        rows = [console_row("1 + 2", "3", 3.2), console_row('"a" + "b"', '"ab"', 1.8),
                console_row("[1] + [2]", "[1, 2]", 0.4)]
        tag = chip("same symbol, different meaning", C_CYAN, size=24).move_to(DOWN * 1.6)

        self.say("b_c")
        self.span(0.0, 0.15, FadeIn(head_t), FadeIn(pnl))
        self.span(0.2, 0.85, LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.8))
        self.span(0.88, 0.98, FadeIn(tag))
        self.finish_line(0.4)
        self.clear_out()


class OP3PyAdd(CAScene):
    NARR = "op"
    CAPTIONS = True

    def construct(self):
        head_t = head("dunder add", "PYTHON")
        eq = VGroup(T("a + b", 52, INK, font=MONO, weight=BOLD), T("=", 40, MUTED),
                    T("a.__add__(b)", 40, C_AMBER, font=MONO, weight=BOLD)).arrange(RIGHT, buff=0.35).move_to(UP * 4.2)
        fit(eq, max_w=FW - 0.8)
        code = ("class Vec:\n    def __init__(self, x, y):\n        self.x, self.y = x, y\n\n"
                "    def __add__(self, o):\n        return Vec(self.x + o.x, self.y + o.y)\n\n"
                "    def __mul__(self, k):\n        return Vec(self.x * k, self.y * k)")
        card = code_card(code, font_size=22, title="vec.py", min_width=8.2)
        fit(card, max_w=8.4, max_h=4.6)
        card.move_to(UP * 0.9)
        o = np.array([-3.2, -3.6, 0])
        s = 0.7
        def P(x, y):
            return o + np.array([x * s, y * s, 0])
        a = vec_arrow(P(0, 0), P(1, 2), C_BLUE)
        b = vec_arrow(P(1, 2), P(4, 3), C_GREEN)
        r = vec_arrow(P(0, 0), P(4, 3), C_AMBER, 7)
        la = T("Vec(1, 2)", 24, C_BLUE, font=MONO).next_to(P(0.5, 1), LEFT, buff=0.15)
        lb = T("Vec(3, 1)", 24, C_GREEN, font=MONO).next_to(P(2.5, 2.5), UP, buff=0.15)
        lr = T("Vec(4, 3)", 26, C_AMBER, font=MONO, weight=BOLD).next_to(P(4, 3), RIGHT, buff=0.15)
        k = vec_arrow(P(0, 0), P(3, 6) if False else P(1.5, 3), C_VIOLET, 6)
        lk = T("Vec(1, 2) * 3 = Vec(3, 6)", 30, C_VIOLET, font=MONO, weight=BOLD).move_to(DOWN * 2.6)
        sc = vec_arrow(P(0, 0), P(1, 2), C_BLUE)

        self.say("b_d")
        self.span(0.0, 0.15, FadeIn(head_t))
        self.span(0.2, 0.6, FadeIn(eq, shift=DOWN * 0.2))
        self.span(0.65, 0.95, FadeIn(card.copy().set_opacity(0.0)))

        self.say("b_e")
        self.span(0.0, 0.2, FadeIn(card))
        self.span(0.25, 0.4, FadeIn(card.block.highlight(4, 5, C_GREEN, 0.2)))
        self.span(0.45, 0.6, GrowArrow(a), FadeIn(la))
        self.span(0.6, 0.75, GrowArrow(b), FadeIn(lb))
        self.span(0.8, 0.95, GrowArrow(r), FadeIn(lr))

        self.say("b_f")
        self.play(FadeOut(a), FadeOut(b), FadeOut(r), FadeOut(la), FadeOut(lb), FadeOut(lr), run_time=0.4)
        self.span(0.0, 0.2, FadeIn(card.block.highlight(7, 8, C_VIOLET, 0.2)))
        self.span(0.3, 0.7, FadeIn(lk, scale=0.9))
        self.finish_line(0.4)
        self.clear_out()


class OP4PyEq(CAScene):
    NARR = "op"
    CAPTIONS = True

    def construct(self):
        head_t = head("The equals trap", "PYTHON")
        c1 = code_card("a = Vec(1, 2)\nb = Vec(1, 2)\nprint(a == b)", font_size=26, title="vec.py", min_width=8.2)
        fit(c1, max_w=8.4)
        c1.move_to(UP * 3.5)
        out1 = T("False", 60, C_RED, font=MONO, weight=BOLD).move_to(UP * 1.2)
        why = T("no __eq__: compares identity", 26, MUTED).move_to(UP * 0.2)
        c2 = code_card("def __eq__(self, o):\n    return (self.x, self.y) == (o.x, o.y)", font_size=24,
                       title="vec.py", min_width=8.2)
        fit(c2, max_w=8.4)
        c2.move_to(DOWN * 1.0)
        out2 = T("True", 60, C_GREEN, font=MONO, weight=BOLD).move_to(DOWN * 2.6)
        chips = VGroup(*[chip(t, C_VIOLET, size=20) for t in ("__str__", "__len__", "__lt__")]).arrange(RIGHT, buff=0.3)
        chips.move_to(DOWN * 2.6)

        self.say("b_g")
        self.span(0.0, 0.15, FadeIn(head_t))
        self.span(0.15, 0.5, FadeIn(c1))
        self.span(0.55, 0.75, FadeIn(out1, scale=0.8))
        self.span(0.78, 0.95, FadeIn(why))

        self.say("b_h")
        self.span(0.0, 0.25, FadeIn(c2))
        self.span(0.3, 0.45, FadeOut(out1), FadeOut(why), FadeIn(out2, scale=0.8))
        self.span(0.55, 0.65, FadeOut(out2))
        self.span(0.65, 0.95, LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in chips], lag_ratio=0.4))
        self.finish_line(0.4)
        self.clear_out()


class OP5JavaNo(CAScene):
    NARR = "op"
    CAPTIONS = True

    def construct(self):
        head_t = head("No custom operators", "JAVA")
        card = code_card("Vec a = new Vec(1, 2);\nVec b = new Vec(3, 1);\nVec c = a + b;", font_size=26,
                         title="Main.java", min_width=8.2)
        fit(card, max_w=8.4)
        card.move_to(UP * 3.4)
        ep = panel(8.2, 2.4, stroke=C_RED, sw=3).move_to(UP * 0.4)
        e1 = T("error: bad operand types for", 26, C_RED, font=MONO, weight=BOLD)
        e2 = T("binary operator '+'", 26, C_RED, font=MONO, weight=BOLD)
        err = VGroup(e1, e2).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(ep)
        ex = panel(8.2, 1.6).move_to(DOWN * 2.2)
        exr = T('"a" + "b"  ->  "ab"', 30, INK, font=MONO)
        exr.move_to(ex)
        exc = chip("the only built-in exception", C_AMBER, size=22).next_to(ex, DOWN, buff=0.25)

        self.say("b_i")
        self.span(0.0, 0.15, FadeIn(head_t))
        self.span(0.15, 0.5, FadeIn(card))
        self.span(0.55, 0.65, FadeIn(card.block.highlight(2, 2, C_RED, 0.3)))
        self.span(0.65, 0.95, FadeIn(ep), FadeIn(err))

        self.say("b_j")
        self.span(0.1, 0.5, FadeIn(ex), FadeIn(exr))
        self.span(0.6, 0.9, FadeIn(exc, shift=UP * 0.2))
        self.finish_line(0.4)
        self.clear_out()


class OP6JavaWorkaround(CAScene):
    NARR = "op"
    CAPTIONS = True

    def construct(self):
        head_t = head("Named methods instead", "JAVA")
        card = code_card("BigInteger a = new BigInteger(\"10\");\nBigInteger b = new BigInteger(\"20\");\n"
                         "System.out.println(a.add(b));   // 30", font_size=22, title="Main.java", min_width=8.2)
        fit(card, max_w=8.4)
        card.move_to(UP * 3.3)
        tag = chip("a.add(b), not a + b", JV, size=24).move_to(UP * 1.2)
        c2 = code_card("a == b        // same object?\na.equals(b)   // same value?", font_size=26,
                       title="Main.java", min_width=8.2)
        fit(c2, max_w=8.4)
        c2.move_to(DOWN * 0.5)
        tag2 = chip("== compares references", C_RED, size=24).move_to(DOWN * 2.3)
        why = T("so code means what it looks like", 32, C_AMBER, weight=BOLD)
        fit(why, max_w=FW - 0.8)
        why.move_to(DOWN * 0.4)

        self.say("b_k")
        self.span(0.0, 0.15, FadeIn(head_t))
        self.span(0.1, 0.4, FadeIn(card))
        self.span(0.4, 0.5, FadeIn(tag, shift=UP * 0.2))
        self.span(0.6, 0.8, FadeIn(c2))
        self.span(0.82, 0.95, FadeIn(tag2))

        self.say("b_l")
        self.play(FadeOut(c2), FadeOut(tag2), run_time=0.4)
        self.span(0.1, 0.6, FadeIn(why, scale=0.9))
        self.finish_line(0.4)
        self.clear_out()


class OP7Recap(CAScene):
    NARR = "op"
    CAPTIONS = True

    def construct(self):
        head_t = head("Power or clarity?", "RECAP")

        def box(title, color, lines, y):
            p = panel(8.2, 2.7, stroke=color, sw=3).move_to([0, y, 0])
            t = T(title, 36, color, weight=BOLD)
            ls = VGroup(*[T(l, 26, INK) for l in lines])
            g = VGroup(t, ls.arrange(DOWN, aligned_edge=LEFT, buff=0.14)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
            fit(g, max_w=7.6)
            g.move_to(p)
            return VGroup(p, g)

        pb = box("PYTHON: power", PY, ["dunder methods", "+  ==  <  *  on your classes", "your objects feel built in"], 3.0)
        jb = box("JAVA: clarity", JV, ["no custom operators", "plus always means the same", "named methods like add, equals"], -0.2)
        q = T("More power, or more clarity?", 40, C_AMBER, weight=BOLD)
        fit(q, max_w=FW - 0.8)
        q.move_to(DOWN * 2.3)

        self.say("b_m")
        self.span(0.0, 0.15, FadeIn(head_t))
        self.span(0.2, 0.6, FadeIn(pb, shift=UP * 0.2))

        self.say("b_n")
        self.span(0.05, 0.4, FadeIn(jb, shift=UP * 0.2))
        self.span(0.7, 0.95, FadeIn(q, scale=0.9))
        self.finish_line(0.8)
