import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.base import *


class PartTwoIntro(NarratedScene):
    """Script 07:57 - 09:11."""

    def build(self):
        self.part_card(1)
        p = Person(C_GRAY, 3.0).move_to(LEFT * 4 + DOWN * 0.3)
        m = mask_for(p, True)
        cr = crack(m.get_center(), m.height * 0.9)
        self.say("It's one thing to notice the mask. It's another thing entirely to watch it crack.",
                 B(FadeIn(p), FadeIn(m), rt=1.2), B(Create(cr), rt=1.2))
        cues = VGroup(clue(icon("fear", 0.7), "A FLASH OF DISCOMFORT"),
                      clue(icon("redirect", 0.5), "A SHIFT IN TONE"),
                      clue(icon("laugh", 0.5), "A NERVOUS LAUGH")
                      ).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(RIGHT * 2.2 + DOWN * 0.2)
        self.say("If you've ever paid attention, you've probably seen it happen. "
                 "A flash of discomfort when someone's beliefs are challenged. "
                 "The way their tone shifts when the subject gets too close. "
                 "The nervous laugh that doesn't match the words.",
                 B(FadeIn(cues[0], shift=LEFT * 0.3), rt=1.5),
                 B(FadeIn(cues[1], shift=LEFT * 0.3), rt=1.5),
                 B(FadeIn(cues[2], shift=LEFT * 0.3), rt=1.5))
        t = T("NOT HARD TO READ. SCARED TO BE SEEN.", 32, C_GOLD, 12).to_edge(DOWN, buff=0.7)
        self.say("These moments aren't mistakes. They're clues. And if you know what to look for, "
                 "you'll begin to understand that people aren't hard to read. They're just scared to be seen.",
                 B(LaggedStart(*[Circumscribe(c, color=C_GOLD) for c in cues], lag_ratio=0.5), rt=3.0),
                 B(Write(t), rt=1.5))
        self.clear(0.8)

        grp, circles, lines, labels = roadmap_group(detailed=False)
        grp.scale(0.9).shift(UP * 0.3)
        for i in (0, 2):
            circles[i].set_opacity(0.35)
            labels[i].set_opacity(0.35)
        self.say("In part one, we explored how people build personas to protect themselves. "
                 "But here in part two, we go deeper into the places where those personas begin to break.",
                 B(FadeIn(grp), rt=1.5),
                 B(Indicate(circles[0], color=C_CYAN), rt=1.2),
                 B(Circumscribe(circles[1], color=C_GOLD), rt=1.5))
        self.clear(0.8)

        pieces = VGroup(*[Square(0.9, color=col, stroke_width=3).set_fill(col, 0.25)
                          for col in (C_CYAN, C_GOLD, C_TEAL, C_RED, C_GRAY, C_CYAN)]
                        ).arrange_in_grid(2, 3, buff=0.0).move_to(ORIGIN)
        seams = VGroup(*[DashedLine(pieces[i].get_corner(UR), pieces[i].get_corner(DR), color=C_TEXT) for i in (0, 1, 3, 4)])
        leaks = VGroup(*[Line(pieces[i].get_center(), pieces[i].get_center() + d * 1.6, color=C_GOLD, stroke_width=3)
                         for i, d in ((0, UL), (2, UR), (3, DL), (5, DR))])
        self.say("Because Nietzsche believed that the self is not a stable thing. It's a performance. "
                 "A stitched-together role meant to survive the world. And the moment it's threatened, the truth leaks out.",
                 B(LaggedStart(*[FadeIn(p_) for p_ in pieces], lag_ratio=0.2), Create(seams), rt=2.0),
                 B(Indicate(pieces, color=C_GOLD), rt=1.0),
                 B(LaggedStart(*[Create(l) for l in leaks], lag_ratio=0.2), rt=2.0))
        big_fear = icon("fear", 2.0).move_to(ORIGIN)
        self.say("Most actions are driven by fear. Let's start here, because it's more universal than you think.",
                 B(FadeOut(pieces), FadeOut(seams), FadeOut(leaks), rt=0.8),
                 B(FadeIn(big_fear, scale=0.6), rt=1.2))


class Truth07(NarratedScene):
    """Script 09:11 - 10:02. Unconscious fear."""

    def build(self):
        chip = self.chip(7, C_GOLD)
        p = Person(C_GRAY, 2.0).move_to(DOWN * 0.1)
        data = [("REJECTION", "Excessive people-pleasing", -2.0, 1.5, -5.3),
                ("FAILURE", "Overpreparation or avoidance", 2.0, 1.5, 5.3),
                ("HUMILIATION", "Defensive behavior", -2.0, -1.5, -5.3),
                ("ABANDONMENT", "Difficulty expressing needs", 2.0, -1.5, 5.3)]
        fears = [node(f, C_RED, 22, 2.2).move_to(pt(fx, fy)) for f, b, fx, fy, bx in data]
        behs = [node(b, C_TEXT, 20, 2.8).move_to(pt(bx, fy)) for f, b, fx, fy, bx in data]
        self.say("Seven. Most actions are driven by unconscious fear. Ask yourself this. Why does someone overexplain? "
                 "Why do they dominate a conversation or disappear completely? Why do they say yes when they clearly mean no?",
                 B(FadeIn(p), rt=1.0),
                 B(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in behs], lag_ratio=0.5), rt=3.0))
        arrows = [Arrow(f, b, buff=0.1, color=C_GRAY, stroke_width=3) for f, b in zip(fears, behs)]
        self.say("Fear. Fear of abandonment, rejection, humiliation, failure. Nietzsche knew that humans rarely act from pure desire. "
                 "They act from a deep fear of loss. Of status. Of love. Of self-worth.",
                 B(LaggedStart(*[AnimationGroup(FadeIn(f), GrowArrow(a)) for f, a in zip(fears, arrows)], lag_ratio=0.6), rt=4.0))
        q = T("WHAT MIGHT THEY BE AFRAID OF LOSING?", 38, C_GOLD, 12).to_edge(DOWN, buff=0.6)
        self.say("So when you want to read someone, stop focusing on what they say they want. "
                 "Instead, ask, what are they afraid of losing? That's where the truth lives.",
                 B(Write(q), rt=2.0), B(LaggedStart(*[Indicate(f, color=C_GOLD) for f in fears], lag_ratio=0.4), rt=2.5))


class Truth08(NarratedScene):
    """Script 10:02 - 10:53. Criticism is a mirror."""

    def build(self):
        chip = self.chip(8, C_GOLD)
        spk = Person(C_GRAY, 2.4).move_to(LEFT * 4.6 + DOWN * 0.6)
        tgt = Person(C_GRAY, 2.4).move_to(RIGHT * 4.6 + DOWN * 0.6)
        mir = mirror(1.4, 2.6).move_to(DOWN * 0.6)
        out = CurvedArrow(spk.head.get_top(), tgt.head.get_top(), angle=-TAU / 5, color=C_RED)
        self.say("Criticism is a mirror. Next time someone constantly critiques others, listen closely. "
                 "Eight. When someone criticizes too much, it's projection. The man who mocks emotional people might be terrified of his own feelings. "
                 "The woman who belittles others for their appearance might be locked in a secret war with her reflection.",
                 B(FadeIn(spk), FadeIn(tgt), FadeIn(mir), rt=1.5),
                 B(Create(out), rt=1.5))
        back = CurvedArrow(tgt.head.get_top(), spk.head.get_top(), angle=TAU / 5, color=C_RED)
        sym = icon("fear", 0.7).move_to(LEFT * 2.4 + DOWN * 0.6)
        self.say("Nietzsche said that judgment is almost never about the other. It's about the self. "
                 "So when you hear repeated criticisms, don't be distracted by the target. "
                 "Instead, trace the line back to the speaker. What part of them are they trying to disown?",
                 B(mir.animate.move_to(LEFT * 2.4 + DOWN * 0.6).rotate(0.35), rt=1.5),
                 B(ReplacementTransform(out, back), rt=1.8),
                 B(FadeIn(sym), rt=1.0))
        cap = T("TRACE THE JUDGMENT BACK TO THE SPEAKER.", 36, C_GOLD, 12).to_edge(DOWN, buff=0.6)
        self.say("Projection isn't just a defense mechanism. It's a confession. "
                 "If you listen right, it tells you exactly where someone's pain lives.",
                 B(Write(cap), rt=2.0))
        self.clear(0.8, keep=[chip])
        cn, ca = chain(["Repeated criticism", "Emotional trigger", "Possible personal insecurity", "Reflection"],
                       [C_RED, C_GOLD, C_GOLD, C_CYAN], w=2.9, size=22)
        VGroup(cn, ca).move_to(UP * 0.2)
        foot = T("SOMETIMES, NOT ALWAYS", 26, C_GRAY).to_edge(DOWN, buff=1.0)
        self.play(chain_anim(cn, ca), run_time=4.0)
        self.play(FadeIn(foot), run_time=1.0)
        self.wait(1.5)


class Truth09(NarratedScene):
    """Script 10:53 - 11:56. False confidence hides guilt."""

    def build(self):
        chip = self.chip(9, C_GOLD)
        p = Person(C_GRAY, 2.6).move_to(LEFT * 3.5 + DOWN * 0.2)
        shield = shield_shape(4.0, C_CYAN).move_to(p)
        top = T("OUTWARD CERTAINTY", 28, C_CYAN, 5).move_to(LEFT * 3.5 + UP * 2.8)
        self.say("Confidence is often guilt in costume. There's a kind of person you've probably met. "
                 "The one who seems overly sure of themselves. Always in control. Always composed.",
                 B(FadeIn(p), Create(shield), rt=1.5), B(Write(top), rt=1.2))
        cks = VGroup(crack(shield.get_center() + UP * 0.9, 0.9, seed=5),
                     crack(shield.get_center() + DOWN * 0.4 + LEFT * 0.4, 0.9, seed=6),
                     crack(shield.get_center() + DOWN * 0.2 + RIGHT * 0.4, 0.9, seed=7))
        self.say("But watch long enough, and you'll see the tension in their jaw, the way they overprepare, the defensiveness under pressure.",
                 B(Create(cks), rt=1.5), B(Wiggle(shield, scale_value=1.04, rotation_angle=0.02 * TAU), rt=1.5))
        hidden = icon("fear", 2.4).move_to(p.get_center()).set_opacity(0.4).set_z_index(-2)
        inner = T("INNER UNCERTAINTY?", 28, C_RED, 5).move_to(LEFT * 3.5 + DOWN * 3.2)
        self.say("Nine. Guilt hides behind false confidence. Nietzsche observed this phenomenon in leaders, teachers, preachers. "
                 "Those who perform certainty because they're scared of being seen.",
                 B(FadeIn(hidden), rt=1.2), B(Write(inner), rt=1.2))
        self.say("When someone is chronically confident, look for the guilt they're trying to bury. "
                 "Maybe it's something they regret. Maybe it's a version of themselves they're trying to prove wrong.",
                 B(Indicate(hidden, color=C_RED), rt=2.0))
        calm = Person(C_TEAL, 2.6).move_to(RIGHT * 3.5 + DOWN * 0.2)
        cl = T("STEADY WITHOUT A SHIELD", 28, C_TEAL, 5).move_to(RIGHT * 3.5 + UP * 2.8)
        self.say("Real peace doesn't perform. So when someone seems too confident, don't be intimidated. Be curious.",
                 B(FadeIn(calm), Write(cl), rt=1.5))
