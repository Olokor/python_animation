import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.base import *


class Truth16(NarratedScene):
    """Script 21:27 - 22:34. Envy."""

    def build(self):
        chip = self.chip(16, C_RED)
        admired = Person(C_GRAY, 2.8).move_to(RIGHT * 3.8 + DOWN * 0.6)
        envier = Person(C_GRAY, 2.8).move_to(LEFT * 3.8 + DOWN * 0.6)
        big_star = star(0.55, C_GOLD).move_to(admired.get_top() + UP * 0.7)
        spot = spotlight(admired.get_top() + UP * 2.4, -2.0, 1.6)
        jag = jagged(envier.get_right() + UP * 0.8, big_star.get_left() + LEFT * 0.2, C_RED)
        self.say("Sixteen. The person they attack is often the person they envy. One of Nietzsche's boldest truths, "
                 "and one of the hardest to admit, is this. People don't always attack because they hate. "
                 "They often attack because they admire, but feel they can never be. Criticism is easier than admiration.",
                 B(FadeIn(admired), FadeIn(envier), FadeIn(spot), rt=1.2),
                 B(FadeIn(big_star, scale=0.5), rt=1.0),
                 B(Create(jag), rt=1.5))
        curved = CurvedArrow(envier.head.get_top() + UP * 0.1, big_star.get_left() + LEFT * 0.1,
                             angle=-TAU / 6, color=C_GOLD)
        small_star = star(0.25, C_GOLD).set_opacity(0.3).move_to(envier.body.get_center())
        self.say("So the person who tears down someone successful, who mocks someone confident, who gossips about someone free, "
                 "isn't just mean. They're in pain. Because to see someone embody a part of you that you've abandoned "
                 "is to be reminded of what you've lost. So instead of celebrating the other, we destroy them.",
                 B(ReplacementTransform(jag, curved), rt=1.8),
                 B(FadeIn(small_star, scale=0.5), rt=1.2))
        cap = T("ENVY CAN SOMETIMES HIDE UNACKNOWLEDGED DESIRE.", 32, C_GOLD, 12).to_edge(DOWN, buff=0.6)
        self.say("But envy is just unspoken desire. It's the soul saying, I want that too, but I don't believe I'm allowed.",
                 B(small_star.animate.set_opacity(1).scale(1.8), rt=2.0), B(Write(cap), rt=1.8))
        own = Arrow(envier.head.get_top() + UP * 0.1, envier.head.get_top() + UP * 1.4, color=C_GOLD, buff=0)
        self.say("If you can see this in others, you become immune to petty hate. If you can see this in yourself, you become free.",
                 B(FadeOut(curved), rt=0.8), B(GrowArrow(own), rt=1.0), B(Indicate(small_star, color=C_GOLD), rt=1.5))


class Truth17(NarratedScene):
    """Script 22:34 - 23:43. Childhood patterns. The centerpiece sequence."""

    def build(self):
        chip = self.chip(17, C_RED)
        child = Person(C_GRAY, 1.5).move_to(LEFT * 5.6 + DOWN * 0.1)
        adult = Person(C_GRAY, 2.8).move_to(RIGHT * 5.6 + DOWN * 0.8)
        lc = T("CHILD", 20, C_GRAY).next_to(child, DOWN, buff=0.2)
        la = T("ADULT", 20, C_GRAY).next_to(adult, DOWN, buff=0.2)
        base_y = child.get_bottom()[1]
        line = Line(child.get_right() + RIGHT * 0.2 + DOWN * 0.6, adult.get_left() + LEFT * 0.2 + DOWN * 0.6,
                    color=C_GOLD, stroke_width=4)
        self.say("Seventeen. People act out their childhood, not their beliefs. You've heard it said, people don't change. "
                 "But Nietzsche would say, people repeat. They repeat the roles they were forced to play. "
                 "The fears they were taught to carry. The dynamics they never escaped.",
                 B(FadeIn(child), FadeIn(lc), rt=1.0),
                 B(FadeIn(adult), FadeIn(la), rt=1.0),
                 B(Create(line), rt=1.5))
        paths = [("Not being heard.", "Interrupting or dominating conversations.", C_CYAN),
                 ("Emotions being punished.", "Suppressing emotions or appearing detached.", C_GOLD),
                 ("Love feeling conditional.", "Constantly seeking approval.", C_RED)]
        lines_keep = VGroup()
        shown = None
        speeches = ["A person who was never heard becomes someone who never listens.",
                    "A person who is punished for expressing emotions becomes cold, logical, detached.",
                    "A person who had to earn love becomes someone who performs for affection, even when it's toxic."]
        for k, (exp, resp, col) in enumerate(paths):
            n1 = node("CHILDHOOD EXPERIENCE\n" + exp, col, 22, 5.6)
            n2 = node("LEARNED RESPONSE\n" + resp, C_TEXT, 22, 5.6)
            ar = Arrow(n1.get_bottom(), n2.get_top(), buff=0.05, color=C_GRAY)
            g = VGroup(n1, n2).arrange(DOWN, buff=0.5)
            g.move_to(UP * 1.4)
            ar = Arrow(n1.get_bottom(), n2.get_top(), buff=0.05, color=C_GRAY)
            arc = ArcBetweenPoints(child.get_bottom() + DOWN * 0.7, adult.get_bottom() + DOWN * 0.7,
                                   angle=0.3 + 0.25 * k, color=col, stroke_width=3)
            beats = [B(FadeIn(n1), rt=1.0), B(GrowArrow(ar), FadeIn(n2), rt=1.2), B(Create(arc), rt=1.2)]
            if shown is not None:
                beats.insert(0, B(FadeOut(shown), rt=0.6))
            self.say(speeches[k], *beats)
            shown = VGroup(n1, n2, ar)
            lines_keep.add(arc)
        mover = child.copy()
        self.add(mover)
        self.say("They think they're acting from beliefs, but really they're just reenacting the past. "
                 "So if you want to read someone, don't just look at who they are. Ask who they had to be.",
                 B(FadeOut(shown), rt=0.8),
                 B(Transform(mover, adult.copy()), rt=3.0))
        cap = T("BEHAVIOR CAN BE BIOGRAPHY.", 44, C_GOLD, 12).move_to(UP * 2.6)
        care = CurvedArrow(adult.get_left() + LEFT * 0.1 + UP * 0.5, child.get_right() + RIGHT * 0.1 + UP * 0.5,
                           angle=TAU / 6, color=C_TEAL)
        hrt = heart(0.4, C_TEAL).move_to(UP * 1.0)
        foot = T("POSSIBLE LEARNED PATTERNS, NOT INEVITABLE OUTCOMES", 24, C_GRAY, 11).to_edge(DOWN, buff=0.5)
        self.say("Because behavior is just biography. And behind every adult is a child still waiting to feel safe.",
                 B(Write(cap), rt=1.8), B(Create(care), FadeIn(hrt, scale=0.5), rt=1.8), B(FadeIn(foot), rt=1.0))


class Truth18(NarratedScene):
    """Script 23:41 - 25:02. Patterns are a confession."""

    def build(self):
        chip = self.chip(18, C_RED)
        p = Person(C_GRAY, 1.5).move_to(DOWN * 0.1)
        ring = Circle(radius=1.9, color=C_TEAL, stroke_width=3)
        orb = VGroup(*[Dot(radius=0.1, color=C_GOLD).move_to(pt(1.9 * np.cos(a), 1.9 * np.sin(a)))
                       for a in (0, TAU / 3, 2 * TAU / 3)])
        self.say("Eighteen. Their patterns are a confession, if you know how to listen. This is the final truth, and it changes everything. "
                 "People don't always know how to express what hurts, but they will show you again and again through patterns.",
                 B(FadeIn(p), Create(ring), FadeIn(orb), rt=1.5),
                 B(Rotate(orb, angle=TAU, about_point=ORIGIN, rate_func=linear), rt=4.0))
        loops = [("A person who ghosts when things get close.", ["Emotional closeness", "Withdrawal", "Distance"], C_CYAN),
                 ("A person who overworks to avoid stillness.", ["Uncertainty", "Overworking", "Temporary relief"], C_GOLD),
                 ("A person who flirts with everyone but connects with no one.", ["Desire for connection", "Avoidance", "Loneliness"], C_RED)]
        self.clear(0.6, keep=[chip])
        p = Person(C_GRAY, 1.4).move_to(DOWN * 0.1)
        self.add(p)
        prev = None
        for text, labels, col in loops:
            nodes, arrows = loop_diagram(labels, radius=1.9, color=col, size=18, w=2.6)
            mark = Dot(radius=0.12, color=C_GOLD).move_to(arrows[1].get_center())
            beats = [B(LaggedStart(*[AnimationGroup(FadeIn(n_), GrowArrow(a_)) for n_, a_ in zip(nodes, arrows)], lag_ratio=0.5), rt=2.5),
                     B(FadeIn(mark), Flash(mark.get_center(), color=C_GOLD), rt=1.0)]
            if prev is not None:
                beats.insert(0, B(FadeOut(prev), rt=0.6))
            self.say(text, *beats)
            prev = VGroup(nodes, arrows, mark)
        conf = VGroup(node("THIS IS HOW I PROTECT MYSELF", C_CYAN, 24, 6.2),
                      node("THIS IS WHERE I WAS HURT", C_GOLD, 24, 6.2),
                      node("THIS IS WHAT I FEAR REPEATING", C_RED, 24, 6.2)).arrange(DOWN, buff=0.4).move_to(RIGHT * 3.4)
        self.say("These aren't random behaviors. They're confessions. They're saying, this is how I protect myself. "
                 "They're saying, this is where I was hurt. They're saying, this is what I fear repeating.",
                 B(FadeOut(prev), p.animate.move_to(LEFT * 4.2), rt=1.0),
                 B(LaggedStart(*[FadeIn(c_, shift=LEFT * 0.3) for c_ in conf], lag_ratio=1.2), rt=5.5))
        self.clear(0.8, keep=[chip])
        ring2 = Circle(radius=1.0, color=C_TEAL, stroke_width=4)
        path = Line(LEFT * 5.0, RIGHT * 4.0, color=C_TEAL, stroke_width=4)
        steps = VGroup(node("NOTICE", C_CYAN, 28, 2.6), node("REFLECT", C_GOLD, 28, 2.6),
                       node("CHOOSE DIFFERENTLY", C_TEAL, 28, 3.6))
        for s_, x in zip(steps, (-3.0, 0.0, 3.0)):
            s_.move_to(pt(x, 0.0))
        aware = icon("mirror", 1.4).move_to(RIGHT * 5.5)
        aw = T("SELF-AWARENESS", 20, C_CYAN).next_to(aware, DOWN, buff=0.2)
        self.say("Nietzsche believed that if you learn to listen deeply, not to words but to patterns, you can hear the truth before it's spoken. "
                 "And when you do, something amazing happens. You stop personalizing. You stop judging. You start understanding.",
                 B(Create(ring2), rt=1.0),
                 B(ReplacementTransform(ring2, path), rt=1.5),
                 B(LaggedStart(*[FadeIn(s_, scale=0.8) for s_ in steps], lag_ratio=0.6), FadeIn(aware), FadeIn(aw), rt=3.5))
        final = T("A PATTERN IS A CLUE, NOT A COMPLETE EXPLANATION.", 36, C_GOLD, 12).to_edge(DOWN, buff=1.0)
        self.say("You become a mirror, not a weapon. You become someone who sees and still chooses grace. "
                 "And that, more than any tactic or trick, is what makes you powerful. You're not just reading people. You're remembering yourself.",
                 B(Indicate(aware, color=C_CYAN), rt=1.5), B(Write(final), rt=2.0))
