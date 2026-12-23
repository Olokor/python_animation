import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.base import *


class Conclusion(NarratedScene):
    """Script 25:02 - 26:17. Understanding without judgment."""

    def build(self):
        center = Person(C_GRAY, 1.6).move_to(ORIGIN)
        names = ["mask", "mirror", "crown", "shield", "spot", "child", "loop"]
        icons = VGroup()
        for i, n in enumerate(names):
            a = PI / 2 - i * TAU / 7
            icons.add(icon(n, 0.9).move_to(pt(4.2 * np.cos(a), 2.6 * np.sin(a))))
        spokes = VGroup(*[Line(center.get_center(), ic.get_center() * 0.8, color=C_GRAY, stroke_width=2) for ic in icons])
        web = VGroup(*[Line(icons[i].get_center(), icons[(i + 2) % 7].get_center(), color=C_GRAY, stroke_width=1)
                       .set_stroke(opacity=0.5) for i in range(7)])
        self.say("Now take a moment and reflect. Every truth we covered wasn't just about other people. It was about you. "
                 "Your own patterns. Your own fears. Your own childhood scripts.",
                 B(FadeIn(center), rt=1.0),
                 B(LaggedStart(*[FadeIn(i_, scale=0.6) for i_ in icons], lag_ratio=0.3), rt=3.0),
                 B(Create(spokes), Create(web), rt=2.0))
        self.say("Because the more clearly you see others, the more clearly you see yourself. "
                 "This isn't the end of the journey. It's the beginning of a new way of seeing.",
                 B(FadeOut(web), rt=1.5), B(Indicate(center, color=C_GOLD), rt=1.5))
        self.clear(0.8)

        cn, ca = chain(["OBSERVE", "UNDERSTAND", "RESPOND WITH COMPASSION"], [C_CYAN, C_GOLD, C_TEAL],
                       w=4.8, size=26, direction=DOWN, buff=0.5)
        VGroup(cn, ca).move_to(LEFT * 4.2)
        a = Person(C_GRAY, 2.4).move_to(RIGHT * 1.6 + DOWN * 0.5)
        b = Person(C_GRAY, 2.4).move_to(RIGHT * 5.2 + DOWN * 0.5)
        mk = mask_for(b, True)
        gaze = Arrow(a.head.get_right() + RIGHT * 0.1, b.head.get_left() + LEFT * 0.1, color=C_CYAN, buff=0)
        self.say("Nietzsche didn't just want us to observe. He wanted us to awaken. "
                 "To know that everything we judge in others is something we carry. "
                 "That everything we admire is something we long to embody.",
                 B(chain_anim(cn, ca), rt=4.0),
                 B(FadeIn(a), FadeIn(b), FadeIn(mk), GrowArrow(gaze), rt=1.5))
        # the mask stays visible as one aspect of the person, not the whole
        self.play(mk.animate.scale(0.5).next_to(b, UP, buff=0.2), b.animate.set_color(C_TEAL), run_time=2.0)
        self.wait(1.0)
        self.clear(0.8)

        close = T("SEE CLEARLY. JUDGE LESS. UNDERSTAND MORE.", 48, C_GOLD, 12.4)
        self.say("So if you've felt seen by this video, if you've recognized patterns in people or in yourself, "
                 "don't keep it to yourself.",
                 B(Write(close), rt=3.0))
        q = T("WHICH OF THE 18 TRUTHS RESONATED WITH YOU?", 42, C_TEXT, 12.4)
        cm = icon("comment", 1.0).next_to(q, DOWN, buff=0.7)
        self.say("Comment below. Which of these 18 truths hit you the hardest? "
                 "Let's build something honest together in a world full of masks.",
                 B(FadeOut(close), rt=0.8), B(Write(q), FadeIn(cm), rt=2.0))
        box = RoundedRectangle(width=3.8, height=1.0, corner_radius=0.2, color=C_RED).set_fill(C_RED, 0.9)
        sub = VGroup(box, T("SUBSCRIBE", 34, C_TEXT).move_to(box)).next_to(q, DOWN, buff=0.7)
        self.say("And if this spoke to you, subscribe. This is just the beginning of learning to see what's hidden, "
                 "and becoming who you really are.",
                 B(FadeOut(cm), FadeIn(sub, shift=UP * 0.3), rt=1.2), B(Indicate(sub), rt=1.2))
        self.wait(1.0)
        # build() ends, NarratedScene.construct() then fades everything out slowly
