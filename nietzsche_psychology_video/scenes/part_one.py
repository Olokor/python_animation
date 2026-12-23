import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.base import *


class PartOneIntro(NarratedScene):
    """Script 01:02 - 02:28. Words, armor, actors, the mask is not the person."""

    def build(self):
        self.part_card(0)

        # --- words are currency, but people speak from survival, ego, fear
        p = Person(C_GRAY, 3.0).move_to(LEFT * 4.5 + DOWN * 0.3)
        words = bubble("WORDS", C_TEXT, 34).move_to(LEFT * 1.5 + UP * 1.5)
        coins = VGroup(*[Circle(radius=0.25, color=C_GOLD, stroke_width=3).set_fill(C_GOLD, 0.4)
                         for _ in range(3)]).arrange(RIGHT, buff=0.3).move_to(LEFT * 1.5 + DOWN * 0.3)
        self.say("From a young age, you're trained to trust what people say. Words are our currency.",
                 B(FadeIn(p), FadeIn(words), rt=1.2),
                 B(LaggedStart(*[FadeIn(c, shift=DOWN * 0.3) for c in coins], lag_ratio=0.3), rt=1.5))

        drivers = VGroup(node("SURVIVAL", C_GOLD, 26, 3.0), node("EGO", C_GOLD, 26, 3.0),
                         node("FEAR", C_RED, 26, 3.0)).arrange(DOWN, buff=0.35).move_to(RIGHT * 4.2)
        arr = Arrow(words.get_right(), drivers.get_left(), color=C_GRAY, buff=0.2)
        self.say("But Nietzsche warned us not to be fooled by language, because people don't speak from truth. "
                 "They speak from survival. From ego. From fear.",
                 B(Indicate(words), GrowArrow(arr), rt=1.2),
                 B(LaggedStart(*[FadeIn(d, shift=LEFT * 0.3) for d in drivers], lag_ratio=0.8), rt=3.0))
        self.clear(0.8)

        # --- surface is armor
        p1 = Person(C_GRAY, 3.0).move_to(LEFT * 3.5 + DOWN * 0.3)
        sh1 = shield_shape(4.0, C_CYAN).move_to(p1)
        self.say("The surface of someone's personality is not them. It's their armor.",
                 B(FadeIn(p1), rt=0.8), B(Create(sh1), rt=1.4))
        m1 = mask_for(p1, True)
        fear = icon("fear", 0.9).move_to(p1.get_center() + LEFT * 2.0 + UP * 0.6)
        lab1 = T("REJECTION", 24, C_RED).next_to(fear, DOWN, buff=0.2)
        self.say("The person who seems overly kind may not be kind at all. They may be terrified of rejection.",
                 B(FadeOut(sh1), FadeIn(m1, shift=DOWN * 0.3), rt=1.0),
                 B(FadeIn(fear), FadeIn(lab1), rt=1.0))
        p2 = Person(C_GRAY, 3.0).move_to(RIGHT * 3.5 + DOWN * 0.3)
        sh2 = shield_shape(4.0, C_CYAN).move_to(p2)
        cks = VGroup(crack(sh2.get_center() + UP * 0.8, 0.9, seed=2),
                     crack(sh2.get_center() + DOWN * 0.3 + RIGHT * 0.3, 0.9, seed=3))
        note = T("HOPING NO ONE NOTICES", 22, C_GRAY, 4.0).next_to(sh2, DOWN, buff=0.15)
        self.say("The one who seems strong may be crumbling underneath, hoping no one notices.",
                 B(FadeIn(p2), Create(sh2), rt=1.2),
                 B(Create(cks), rt=1.2),
                 B(sh2.animate.set_stroke(C_RED), FadeIn(note), rt=1.0))
        self.clear(0.8)

        # --- actors in a play
        floor = Line(LEFT * 4, RIGHT * 4, color=C_GRAY).shift(DOWN * 0.6)
        curt = VGroup(Rectangle(width=1.2, height=4.4, color=C_RED, fill_opacity=0.35, stroke_width=0).move_to(LEFT * 5.4 + UP * 0.6),
                      Rectangle(width=1.2, height=4.4, color=C_RED, fill_opacity=0.35, stroke_width=0).move_to(RIGHT * 5.4 + UP * 0.6))
        actor = Person(C_GRAY, 2.4).move_to(UP * 0.6)
        am = mask_for(actor, True)
        spot = spotlight(pt(0, 3.4), -0.6, 1.8)
        play_t = T("A PLAY THEY DIDN'T WRITE", 28, C_GRAY).to_edge(UP, buff=0.5)
        self.say("And what's most deceptive about humans is, they don't even know they're doing it. "
                 "Most people are actors in a play they didn't write.",
                 B(FadeIn(curt), Create(floor), FadeIn(spot), rt=1.4),
                 B(FadeIn(actor), FadeIn(am), Write(play_t), rt=1.4))
        ch_n, ch_a = chain(["SMILES", "OPINIONS", "TONE", "WHAT KEPT THEM SAFE"],
                           [C_TEXT, C_TEXT, C_TEXT, C_GOLD], w=2.6, size=20)
        VGroup(ch_n, ch_a).move_to(DOWN * 2.6)
        self.say("Their smiles, their opinions, their tone, all shaped by what kept them safe.",
                 B(chain_anim(ch_n, ch_a), rt=3.5))
        s1 = T("HIDING FROM YOU", 34, C_GRAY).move_to(DOWN * 2.2)
        strike = Line(s1.get_left(), s1.get_right(), color=C_RED, stroke_width=5)
        s2 = T("HIDING FROM THEMSELVES", 38, C_GOLD).move_to(DOWN * 3.1)
        loop_arrow = CurvedArrow(actor.get_right() + RIGHT * 0.2, actor.get_left() + LEFT * 0.2,
                                 angle=TAU / 3, color=C_GOLD)
        self.say("And this is why most people aren't hiding from you. They're hiding from themselves.",
                 B(FadeOut(ch_n), FadeOut(ch_a), rt=0.6),
                 B(FadeIn(s1), Create(strike), rt=1.0),
                 B(Write(s2), Create(loop_arrow), rt=1.6))
        self.clear(0.8)

        # --- the mask is not the person
        pp = Person(C_GRAY, 3.0).move_to(LEFT * 4.2 + DOWN * 0.2)
        mk = make_mask(True, C_TEXT, C_BG).scale(1.6).move_to(RIGHT * 4.2 + UP * 0.2)
        neq = T("!=", 80, C_GOLD)
        lp = T("THE PERSON", 26, C_GRAY).next_to(pp, DOWN, buff=0.3)
        lm = T("THE MASK", 26, C_GRAY).next_to(mk, DOWN, buff=0.5)
        self.say("Nietzsche once said, 'Every profound spirit needs a mask.' But he didn't mean that as an insult. "
                 "He meant it as a warning, to not confuse the mask with the person.",
                 B(FadeIn(pp), FadeIn(lp), rt=1.0),
                 B(FadeIn(mk), FadeIn(lm), rt=1.0),
                 B(Write(neq), rt=1.0),
                 B(Indicate(neq, color=C_GOLD), rt=1.2))


class Truth01(NarratedScene):
    """Script 02:28 - 03:17. Everyone wears a mask to survive."""

    def build(self):
        chip = self.chip(1, C_CYAN)
        p = Person(C_GRAY, 3.0).move_to(LEFT * 4 + DOWN * 0.3)
        m = mask_for(p, True)
        cr = crack(m.get_center(), m.height * 0.9)
        self.say("Here's what no one tells you. People leak the truth all the time. Not in their words, but in the cracks.",
                 B(FadeIn(p), rt=1.0), B(FadeIn(m), rt=0.8), B(Create(cr), rt=0.8))
        cues = VGroup(clue(icon("eye"), "LOOKING AWAY"),
                      clue(icon("laugh"), "LAUGHING TOO LONG"),
                      clue(icon("redirect"), "CHANGING THE SUBJECT")
                      ).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(RIGHT * 2.2 + DOWN * 0.2)
        self.say("The moments they look away. The way they laugh too long. "
                 "The way they quickly change the subject when it gets too close.",
                 B(FadeIn(cues[0], shift=LEFT * 0.3), rt=1.0),
                 B(FadeIn(cues[1], shift=LEFT * 0.3), rt=1.0),
                 B(FadeIn(cues[2], shift=LEFT * 0.3), rt=1.0))

        self.clear(0.7, keep=[chip])
        p = Person(C_GRAY, 3.0).move_to(DOWN * 0.3)
        m = mask_for(p, True)
        target = m.get_center().copy()
        m.shift(UP * 2.0).set_opacity(0)
        title = T("EVERYONE WEARS A MASK TO SURVIVE", 36, C_GOLD, 12).to_edge(UP, buff=0.8)
        self.say("And Nietzsche's first psychological truth is this one. One. Everyone wears a mask to survive.",
                 B(Write(title), FadeIn(p), rt=1.8))
        ext = T("EXTERIOR: ACCEPTANCE", 26, C_GOLD, 4.2).move_to(RIGHT * 4.3 + UP * 0.8)
        l1 = Line(m.get_right() + RIGHT * 0.1, ext.get_left() + LEFT * 0.1, color=C_GOLD, stroke_width=2)
        fear = icon("fear", 0.9).move_to(LEFT * 2.2 + DOWN * 0.3)
        inn = T("INTERIOR: FEAR", 26, C_RED, 4.2).move_to(LEFT * 4.6 + DOWN * 0.3)
        self.say("Not because they're fake, but because they're scared to survive society. "
                 "People create a version of themselves they hope will be accepted.",
                 B(m.animate.move_to(target).set_opacity(1), rt=1.5),
                 B(FadeIn(ext), Create(l1), rt=1.0),
                 B(FadeIn(fear), FadeIn(inn), rt=1.2))
        cr = crack(target, m.height * 0.9)
        self.say("But masks aren't perfect. They slip. And the first sign of truth is tension.",
                 B(Create(cr), rt=0.8),
                 B(m.animate.shift(RIGHT * 0.25).rotate(-0.2), rt=0.9),
                 B(Indicate(fear, color=C_RED), rt=0.8))
        foot = T("A MASK PROTECTS. IT DOES NOT ALWAYS DECEIVE.", 26, C_GRAY, 11).to_edge(DOWN, buff=0.6)
        self.say("Watch for what makes someone uncomfortable. That's where the real person begins.",
                 B(Circumscribe(fear, color=C_GOLD), rt=1.5), B(FadeIn(foot), rt=1.0))


class Truth02(NarratedScene):
    """Script 03:17 - 03:56. Projection."""

    def build(self):
        chip = self.chip(2, C_CYAN)
        A = Person(C_GRAY, 2.6).move_to(LEFT * 4.4 + DOWN * 0.4)
        Bp = Person(C_GRAY, 2.6).move_to(RIGHT * 4.4 + DOWN * 0.4)
        arm = Line(A.body.get_right() + UP * 0.2, A.body.get_right() + RIGHT * 1.3 + UP * 0.1,
                   color=C_TEXT, stroke_width=6)
        accuse = DashedLine(arm.get_end(), Bp.head.get_left(), color=C_RED)
        spot = spotlight(Bp.get_top() + UP * 1.8, Bp.get_bottom()[1] - 0.2, 1.3)
        sym = icon("fear", 0.7).move_to(Bp.get_top() + UP * 0.6)
        title = T("PROJECTION", 56, C_GOLD).to_edge(UP, buff=0.5)
        self.say("Two. What someone hates in others reveals what they're hiding in themselves. "
                 "This is one of Nietzsche's sharpest insights. Projection.",
                 B(FadeIn(A), FadeIn(Bp), rt=1.0),
                 B(Create(arm), Create(accuse), rt=1.0),
                 B(FadeIn(spot), FadeIn(sym), rt=1.0),
                 B(Write(title), rt=1.2))
        mir = mirror(1.5, 2.6).move_to(DOWN * 0.3)
        shadow = Person("#15171C", 2.6).move_to(A.get_center() + LEFT * 0.75 + DOWN * 0.05)
        shadow.set_stroke(C_RED, 1.2).set_z_index(-1)
        sym2 = icon("fear", 0.6).move_to(shadow.body.get_center())
        self.say("When someone constantly mocks arrogance, they're often insecure about their own self-worth. "
                 "When someone can't stop pointing out dishonesty in others, they're usually hiding a truth they haven't faced. "
                 "We hate in others what we're afraid to admit in ourselves.",
                 B(FadeOut(accuse), FadeOut(arm), FadeIn(mir), rt=1.2),
                 B(FadeIn(shadow), rt=1.0),
                 B(TransformFromCopy(sym, sym2), rt=1.8),
                 B(Indicate(sym2, color=C_RED), rt=1.0))
        self.clear(0.8, keep=[chip])
        cn, ca = chain(["Criticism", "Emotional trigger", "Possible unresolved insecurity", "Self-reflection"],
                       [C_RED, C_GOLD, C_GOLD, C_CYAN], w=2.9, size=22)
        VGroup(cn, ca).move_to(UP * 0.4)
        foot = T("A POSSIBILITY TO EXPLORE, NOT A VERDICT", 26, C_GRAY, 11).to_edge(DOWN, buff=1.0)
        self.say("So when you want to read someone, don't just look at what they admire. Look at what they criticize, and why.",
                 B(chain_anim(cn, ca), rt=5.0), B(FadeIn(foot), rt=1.0))


class Truth03(NarratedScene):
    """Script 03:56 - 04:32. Silence reveals more than words."""

    def build(self):
        chip = self.chip(3, C_CYAN)
        p = Person(C_GRAY, 3.0).move_to(LEFT * 3.5 + DOWN * 0.3)
        bub = bubble("WORDS", C_TEXT, 34).move_to(LEFT * 2.2 + UP * 1.9)
        dots = VGroup(*[Dot(radius=0.1, color=C_GRAY) for _ in range(3)]).arrange(RIGHT, buff=0.25).move_to(bub.get_center())
        self.say("Three. Silence reveals more than words. Nietzsche didn't believe truth came from talking. "
                 "In fact, he saw language as a tool of the herd, often used to avoid confronting reality.",
                 B(FadeIn(p), FadeIn(bub), rt=1.2),
                 B(FadeOut(bub), rt=1.0),
                 B(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.4), rt=1.2))
        cues = VGroup(clue(icon("eye"), "LOOKING AWAY"),
                      clue(icon("silence"), "AN UNFINISHED SENTENCE"),
                      clue(T("?", 50, C_GOLD), "AN UNANSWERED QUESTION")
                      ).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(RIGHT * 2.8 + DOWN * 0.2)
        self.say("When someone pauses before answering, when they dodge certain topics, "
                 "when they give short, rehearsed replies to deep questions, that silence is louder than speech.",
                 B(FadeIn(cues[0], shift=LEFT * 0.3), rt=1.3),
                 B(FadeIn(cues[1], shift=LEFT * 0.3), rt=1.3),
                 B(FadeIn(cues[2], shift=LEFT * 0.3), rt=1.3),
                 B(Indicate(cues[2][0], color=C_GOLD), rt=1.0))
        self.clear(0.8, keep=[chip])
        beam = Line(LEFT * 3, RIGHT * 3, color=C_TEXT, stroke_width=6).shift(UP * 1.4)
        post = Line(beam.get_center(), beam.get_center() + DOWN * 2.2, color=C_GRAY, stroke_width=6)
        base = Triangle(color=C_GRAY, stroke_width=4).scale(0.5).move_to(post.get_end() + DOWN * 0.2)
        left = VGroup(Line(beam.get_start(), beam.get_start() + DOWN * 1.0, color=C_GRAY),
                      node("SPOKEN WORDS", C_TEXT, 24, 3.0)).arrange(DOWN, buff=0)
        left.move_to(beam.get_start() + DOWN * 0.8)
        right = VGroup(Line(beam.get_end(), beam.get_end() + DOWN * 1.0, color=C_GRAY),
                       node("OBSERVABLE BEHAVIOR", C_GOLD, 24, 3.4)).arrange(DOWN, buff=0)
        right.move_to(beam.get_end() + DOWN * 0.8)
        foot = T("SILENCE GIVES CONTEXT. IT DOES NOT PROVE WHAT SOMEONE THINKS.", 26, C_GRAY, 12).to_edge(DOWN, buff=0.6)
        self.say("A person avoiding vulnerability is revealing everything about what they fear.",
                 B(FadeIn(VGroup(beam, post, base)), FadeIn(left), FadeIn(right), rt=1.5),
                 B(Rotate(beam, angle=-0.2), left.animate.shift(UP * 0.6), right.animate.shift(DOWN * 0.6), rt=1.5),
                 B(FadeIn(foot), rt=1.0))
