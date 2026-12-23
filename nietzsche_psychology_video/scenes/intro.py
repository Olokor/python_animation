import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.base import *


class Opening(NarratedScene):
    """Script 00:00 - 00:30. Silhouette, mask, crack, clues, title."""

    def build(self):
        dust = particles(34, 1)
        person = Person("#1E2128", 3.2).shift(DOWN * 0.3)
        person.set_stroke(C_GRAY, 1.5)
        self.play(FadeIn(dust), FadeIn(person), run_time=2.0)

        mask = mask_for(person, True)
        target = mask.get_center().copy()
        mask.shift(UP * 2.2).set_opacity(0)
        self.play(mask.animate.move_to(target).set_opacity(1), run_time=1.6)

        t1 = T("YOU ALREADY KNOW MORE THAN YOU THINK.", 40, C_TEXT, 12.4).to_edge(DOWN, buff=0.7)
        self.say("You already know more than you think.", B(Write(t1), rt=1.8))

        cr = crack(target, mask.height * 0.95)
        under = expression(person, False, C_RED)
        t2 = T("YOU JUST HAVEN'T LEARNED TO READ THE SIGNS.", 40, C_GOLD, 12.4).to_edge(DOWN, buff=0.7)
        self.say("You just don't know how to read the signs yet.",
                 B(FadeOut(t1), rt=0.4),
                 B(Create(cr), rt=0.7),
                 B(mask.animate.set_opacity(0.3), FadeIn(under), rt=0.8),
                 B(Write(t2), rt=1.4))

        eye = VGroup(Ellipse(width=1.0, height=0.5, color=C_TEXT, stroke_width=3),
                     Dot(radius=0.1, color=C_CYAN)).move_to(LEFT * 4 + UP * 1.2)
        chat = bubble("...", C_TEXT, 30, 2.0).move_to(RIGHT * 4 + UP * 1.2)
        broken = VGroup(Line(LEFT * 0.6, LEFT * 0.1), Line(RIGHT * 0.1, RIGHT * 0.6))
        broken.set_color(C_RED).set_stroke(width=4).move_to(LEFT * 4 + DOWN * 1.6)
        smile = Arc(radius=0.45, start_angle=PI + 0.5, angle=PI - 1.0, color=C_GOLD,
                    stroke_width=4).set_stroke(opacity=0.45).move_to(RIGHT * 4 + DOWN * 1.6)
        clues = VGroup(eye, chat, broken, smile)
        glow = VGroup(Circle(radius=0.45, color=C_GOLD, stroke_width=2).set_stroke(opacity=0.4),
                      Circle(radius=0.28, color=C_GOLD, stroke_width=2).set_stroke(opacity=0.6),
                      Dot(radius=0.12, color=C_GOLD)).move_to(UP * 2.7)
        lines = VGroup(*[Line(c.get_center(), glow.get_center(), color=C_GOLD, stroke_width=2)
                         .set_stroke(opacity=0.5) for c in clues]).set_z_index(-1)

        self.say("Because every person leaves clues.",
                 B(FadeOut(t2), mask.animate.set_opacity(1), FadeOut(under), rt=0.6),
                 B(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in clues], lag_ratio=0.35), rt=2.0),
                 B(eye[1].animate.shift(RIGHT * 0.2), rt=0.5))

        sh = shards(target, 0.5)
        title = T("18 PSYCHOLOGICAL TRUTHS", 60, C_GOLD, 12.2).shift(UP * 0.4)
        sub = T("How to Understand People Beneath the Mask", 32, C_TEXT, 11, NORMAL, ITALIC)
        sub.next_to(title, DOWN, buff=0.4)

        def scatter():
            outs = []
            for s in sh:
                d = s.get_center() - target
                d = d / np.linalg.norm(d)
                outs.append(s.animate.shift(d * 1.8).rotate(1.0).set_opacity(0))
            return outs

        self.say("And Nietzsche's 18 truths will teach you how to find them, and what they mean.",
                 B(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.2), FadeIn(glow), rt=1.6),
                 B(FadeOut(mask), FadeOut(cr), FadeIn(sh), rt=0.2),
                 B(scatter, rt=1.2),
                 B(FadeOut(clues), FadeOut(lines), FadeOut(glow), FadeOut(person), rt=0.7),
                 B(Write(title), rt=1.2),
                 B(FadeIn(sub, shift=UP * 0.2), rt=0.8))

        self.say("This is the skill no one teaches you. But once you see it, you can't unsee it.",
                 B(dust.animate.shift(UP * 0.3), rt=4.0))


class Roadmap(NarratedScene):
    """Script 00:30 - 01:02. Three-stage roadmap."""

    def build(self):
        head = T("THREE PARTS. ONE JOURNEY INWARD.", 36, C_TEXT, 12).to_edge(UP, buff=0.7)
        grp, circles, lines, labels = roadmap_group(detailed=True)

        seq = Succession(
            FadeIn(VGroup(circles[0], labels[0]), shift=UP * 0.2),
            Create(lines[0]),
            FadeIn(VGroup(circles[1], labels[1]), shift=UP * 0.2),
            Create(lines[1]),
            FadeIn(VGroup(circles[2], labels[2]), shift=UP * 0.2),
        )
        self.say("But this video isn't a quick list or surface level advice. "
                 "It's a complete breakdown divided into three powerful parts, each building on the last.",
                 B(Write(head), rt=1.2), B(seq, rt=6.0))

        self.say("If you skip ahead or miss one, you'll lose the depth that makes this truly work.",
                 B(LaggedStart(*[Circumscribe(c, color=C_GOLD) for c in circles], lag_ratio=0.5), rt=3.5))

        left = T("SURFACE", 26, C_GRAY).move_to(LEFT * 5.5 + DOWN * 3.3)
        right = T("DEEPEST LAYER", 26, C_GRAY).move_to(RIGHT * 5.0 + DOWN * 3.3)
        arrow = Arrow(left.get_right() + RIGHT * 0.2, right.get_left() + LEFT * 0.2, color=C_GOLD, buff=0)
        a = T("UNDERSTAND OTHERS", 34, C_TEXT, 8).move_to(UP * 3.2)
        b = T("UNDERSTAND YOURSELF", 34, C_GOLD, 8).move_to(UP * 3.2)
        self.say("So stay with me, because by the end of all three parts, you won't just understand others. "
                 "You'll understand yourself in ways you never expected.",
                 B(FadeOut(head), FadeIn(left), FadeIn(right), GrowArrow(arrow), rt=1.5),
                 B(FadeIn(a), rt=0.8),
                 B(ReplacementTransform(a, b), rt=1.5))
