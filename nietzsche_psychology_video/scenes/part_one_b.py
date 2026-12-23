import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.base import *


class Truth04(NarratedScene):
    """Script 04:32 - 05:06. Excessive virtue and vanity."""

    def build(self):
        chip = self.chip(4, C_CYAN)
        podium = Rectangle(width=2.4, height=1.0, color=C_GRAY, stroke_width=3).set_fill(C_DARK, 1)
        podium.move_to(LEFT * 3.5 + DOWN * 2.6)
        p = Person(C_GRAY, 2.6).move_to(LEFT * 3.5 + DOWN * 0.8)
        badge = VGroup(star(0.5, C_GOLD), T("VIRTUE", 18, C_BG)).move_to(LEFT * 3.5 + UP * 1.4)
        self.say("Four. Excessive virtue is often disguised vanity. Be wary of the person who loudly proclaims their purity. "
                 "The one always correcting others, always preaching.",
                 B(FadeIn(podium), FadeIn(p), rt=1.2),
                 B(FadeIn(badge, scale=0.5), rt=1.0),
                 B(badge.animate.scale(1.8), rt=1.8))
        crown = crown_shape(2.4, C_GOLD).set_opacity(0.3).move_to(p.head.get_center() + UP * 0.4).set_z_index(-1)
        will = T("THE WILL TO POWER, IN DISGUISE", 28, C_GOLD, 7).move_to(RIGHT * 2.8 + UP * 2.3)
        self.say("Nietzsche called this the will to power in disguise. Sometimes morality becomes a mask for superiority. "
                 "The louder the virtue signal, the more likely there's something being hidden behind it.",
                 B(FadeIn(crown, scale=0.7), rt=1.5), B(Write(will), rt=1.5))
        quiet = Person(C_TEAL, 2.4).move_to(RIGHT * 2.8 + DOWN * 0.9)
        helped = Person(C_GRAY, 1.7).move_to(RIGHT * 4.8 + DOWN * 1.35)
        gift = Square(0.3, color=C_GOLD, stroke_width=3).set_fill(C_GOLD, 0.5).move_to(RIGHT * 3.8 + DOWN * 1.1)
        self.say("Real goodness doesn't need applause.",
                 B(FadeOut(will), FadeIn(quiet), FadeIn(helped), rt=1.0),
                 B(FadeIn(gift), rt=0.8))
        self.clear(0.8, keep=[chip])
        head = T("PERFORMANCE VS. CHARACTER", 44, C_GOLD, 12).to_edge(UP, buff=1.0)
        c1n, c1a = chain(["Public declaration", "Claimed virtue"], [C_TEXT, C_GOLD], w=4.2, size=24)
        c2n, c2a = chain(["Consistent behavior", "Stronger evidence of character"], [C_TEXT, C_TEAL], w=4.8, size=24)
        VGroup(c1n, c1a).move_to(UP * 0.5)
        VGroup(c2n, c2a).move_to(DOWN * 1.3)
        foot = T("A MISMATCH IS POSSIBLE. IT IS NOT ALWAYS THERE.", 26, C_GRAY, 11).to_edge(DOWN, buff=0.7)
        self.play(Write(head), run_time=1.2)
        self.play(chain_anim(c1n, c1a), run_time=2.0)
        self.play(chain_anim(c2n, c2a), run_time=2.0)
        self.play(FadeIn(foot), run_time=1.0)
        self.wait(1.5)


class Truth05(NarratedScene):
    """Script 05:06 - 05:56. Self-deception."""

    def build(self):
        chip = self.chip(5, C_CYAN)
        p = Person(C_GRAY, 3.0).move_to(LEFT * 3.6 + DOWN * 0.5)
        mir = mirror(2.0, 3.4).move_to(RIGHT * 1.6 + DOWN * 0.5)
        refl = Person(C_GRAY, 2.2).move_to(mir.get_center()).set_opacity(0.6)
        self.say("Five. People don't lie to you first. They lie to themselves. This one changes everything.",
                 B(FadeIn(p), FadeIn(mir), rt=1.2), B(FadeIn(refl), rt=1.0))
        b1 = bubble("I'M FINE.", C_TEXT, 34).move_to(LEFT * 3.6 + UP * 2.3)
        b2 = bubble("I DON'T CARE.", C_TEXT, 34).move_to(LEFT * 3.6 + UP * 2.3)
        cr = crack(mir.get_center(), 1.8, C_RED, seed=4)
        dim = icon("fear", 0.6).move_to(mir.get_center() + DOWN * 0.3)
        mk = mask_for(p, True)
        self.say("The lies you hear from people. I'm fine. I'm over it. I don't care. Aren't lies to hurt you. "
                 "They're lies they've rehearsed so often they believe them.",
                 B(FadeIn(b1), rt=0.8),
                 B(Create(cr), FadeIn(dim), rt=1.2),
                 B(ReplacementTransform(b1, b2), rt=1.0),
                 B(FadeIn(mk), rt=1.0))
        self.clear(0.8, keep=[chip])
        nodes, arrows = loop_diagram(["Pain", "Protective explanation", "Repeated belief", "Self-deception"],
                                     radius=2.0, color=C_CYAN, size=20, w=2.8, center=UP * 0.3)
        self.say("Nietzsche understood self-deception not as evil, but as defense. A way to keep functioning in a painful world.",
                 B(LaggedStart(*[AnimationGroup(FadeIn(n), GrowArrow(a)) for n, a in zip(nodes, arrows)], lag_ratio=0.5), rt=3.5),
                 B(LaggedStart(*[Indicate(n, color=C_GOLD) for n in nodes], lag_ratio=0.5), rt=3.0))
        q = T("WHAT AM I AVOIDING?", 44, C_GOLD, 10).move_to(DOWN * 3.3)
        self.say("So when someone's story doesn't quite add up, don't assume they're trying to deceive you. "
                 "Realize they've been doing it to themselves far longer. "
                 "And that's what makes reading them possible, because the inconsistencies reveal the truth.",
                 B(arrows[3].animate.set_color(C_GOLD), Flash(arrows[3].get_center(), color=C_GOLD), rt=1.0),
                 B(Write(q), rt=1.4))


class Truth06(NarratedScene):
    """Script 05:56 - 06:36. Superiority hides inferiority."""

    def build(self):
        chip = self.chip(6, C_CYAN)
        blocks = VGroup(*[Rectangle(width=2.6 - 0.2 * i, height=0.7, color=C_GRAY, stroke_width=3).set_fill(C_DARK, 1)
                          for i in range(3)]).arrange(UP, buff=0).move_to(LEFT * 3.4 + DOWN * 2.3)
        big = Person(C_GRAY, 2.2).next_to(blocks, UP, buff=0)
        crown = crown_shape(1.1, C_GOLD).next_to(big.head, UP, buff=-0.05)
        stack = VGroup(blocks, big, crown)
        self.say("Six. Where someone feels superior, they're hiding inferiority. This is pure Nietzsche. "
                 "He believed that superiority is often overcompensation.",
                 B(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in blocks], lag_ratio=0.3), rt=1.5),
                 B(FadeIn(big), FadeIn(crown, shift=DOWN * 0.3), rt=1.5))
        hidden = Person(C_RED, 1.3).move_to(stack.get_center() + RIGHT * 0.9 + DOWN * 0.2).set_opacity(0.0)
        self.add(hidden)  # invisible until revealed
        eq = T("LOUD CONFIDENCE != INNER SECURITY", 36, C_GOLD, 12).to_edge(UP, buff=0.9)
        self.say("If someone constantly reminds you of their accomplishments, they likely fear they're not enough. "
                 "If someone puts others down casually, they're probably terrified of being overlooked. "
                 "Real confidence doesn't compete. It just is.",
                 B(Write(eq), rt=1.4),
                 B(stack.animate.rotate(0.05, about_point=blocks.get_bottom()), rt=0.8),
                 B(lambda: [stack.animate.rotate(-0.1, about_point=blocks.get_bottom())], rt=0.8),
                 B(lambda: [stack.animate.rotate(0.05, about_point=blocks.get_bottom()), hidden.animate.set_opacity(0.9)], rt=1.2))
        kid = Person(C_RED, 1.4).move_to(LEFT * 3.4 + DOWN * 0.8)
        kc = crown_shape(0.9, C_GOLD).next_to(kid.head, UP, buff=-0.05)
        grounded = Person(C_TEAL, 2.4).move_to(RIGHT * 3.4 + DOWN * 1.0)
        gl = T("GROUNDED. NO CROWN. NO PEDESTAL.", 24, C_TEAL, 5).next_to(grounded, DOWN, buff=0.3)
        self.say("So if someone needs to dominate, control, or prove, look deeper. "
                 "Behind the throne, you'll often find a scared child wearing a crown.",
                 B(FadeOut(stack), FadeOut(hidden), rt=1.0),
                 B(FadeIn(kid), FadeIn(kc, shift=DOWN * 0.3), rt=1.2))
        foot = T("NOT ALL CONFIDENCE IS A MASK", 26, C_GRAY, 10).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(grounded), FadeIn(gl), FadeIn(foot), run_time=1.5)
        self.wait(2.0)


class PartOneOutro(NarratedScene):
    """Script 06:36 - 07:57. Compassion, call to action, transition to Part Two."""

    def build(self):
        head = T("READING PEOPLE IS NOT ABOUT JUDGING THEM", 36, C_TEXT, 12).to_edge(UP, buff=0.8)
        self.say("Reading people isn't about judging them. It's about understanding their core.",
                 B(Write(head), rt=2.0))
        rows = []
        data = [("INTERRUPTS CONSTANTLY", "FEAR OF BEING FORGOTTEN", C_GOLD),
                ("POSTS OBSESSIVELY ABOUT HAPPINESS", "A POSSIBLE CRY FOR HELP", C_RED),
                ("AVOIDS EYE CONTACT, SAYS I'M FINE", "LISTEN TO THE BODY", C_CYAN)]
        for i, (a, b, col) in enumerate(data):
            n, ar = chain([a, b], [C_TEXT, col], w=5.2, size=22)
            VGroup(n, ar).move_to(UP * (1.2 - i * 1.5))
            rows.append((n, ar))
        self.say("When someone interrupts constantly, you now know it's not always arrogance. It might be fear of being forgotten.",
                 B(chain_anim(*rows[0]), rt=2.5))
        self.say("When someone posts obsessively about happiness, it may be a cry for help.",
                 B(chain_anim(*rows[1]), rt=2.5))
        self.say("When someone avoids eye contact while saying 'I'm fine,' you know to listen to the body, not the sentence.",
                 B(chain_anim(*rows[2]), rt=2.5))
        self.clear(0.8)

        pa = Person(C_GRAY, 2.6).move_to(LEFT * 3.5 + DOWN * 0.5)
        pb = Person(C_GRAY, 2.6).move_to(RIGHT * 3.5 + DOWN * 0.5)
        link = Line(pa.get_right() + RIGHT * 0.2, pb.get_left() + LEFT * 0.2, color=C_TEAL, stroke_width=5)
        hrt = heart(0.5, C_TEAL).move_to(link.get_center())
        npw = T("POWER", 34, C_GRAY).move_to(UP * 2.4 + LEFT * 2.2)
        strike = Line(npw.get_left(), npw.get_right(), color=C_RED, stroke_width=5)
        com = T("COMPASSION", 38, C_TEAL).move_to(UP * 2.4 + RIGHT * 2.2)
        self.say("Use these truths not to gain power, but to extend compassion. "
                 "Because the more clearly you see someone, the less likely you are to hate them.",
                 B(FadeIn(pa), FadeIn(pb), rt=1.0),
                 B(FadeIn(npw), Create(strike), rt=1.0),
                 B(Write(com), rt=1.2))
        self.say("And that's Nietzsche's secret. He didn't want you to see through others so you could control them. "
                 "He wanted you to see through them so you could stop being fooled and start connecting.",
                 B(Create(link), rt=1.5), B(FadeIn(hrt, scale=0.5), rt=1.0), B(Indicate(hrt), rt=1.0))
        self.clear(0.8)

        cm = VGroup(icon("comment", 1.0), T("COMMENT", 34, C_TEXT)).arrange(DOWN, buff=0.25).move_to(LEFT * 3)
        sub_box = RoundedRectangle(width=3.6, height=1.0, corner_radius=0.2, color=C_RED).set_fill(C_RED, 0.9)
        sub = VGroup(sub_box, T("SUBSCRIBE", 34, C_TEXT).move_to(sub_box)).move_to(RIGHT * 3)
        self.say("And if you've ever looked at someone and felt like you were only seeing the surface, "
                 "if you've ever wished you could decode what's really going on beneath the mask, drop a comment below. "
                 "Let's talk about the moments when people showed you the truth without saying a word.",
                 B(FadeIn(cm, shift=UP * 0.3), rt=1.5))
        self.say("And if this video helped you see people differently, subscribe. "
                 "There's much more coming, and you'll want to see the rest of Nietzsche's truths unfold.",
                 B(FadeIn(sub, shift=UP * 0.3), rt=1.5), B(Indicate(sub), rt=1.0))
        self.clear(0.8)

        # --- transition: six symbols circle, mask cracks
        names = ["mask", "mirror", "silence", "badge", "crown", "shield"]
        icons = VGroup(*[icon(n, 1.0).move_to(2.4 * pt(np.cos(PI / 2 - i * TAU / 6), np.sin(PI / 2 - i * TAU / 6)))
                         for i, n in enumerate(names)])
        ring = Circle(radius=2.4, color=C_GRAY, stroke_width=2)
        self.play(Create(ring), LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.2), run_time=2.0)
        self.play(Rotate(VGroup(icons, ring), angle=TAU / 3, about_point=ORIGIN), run_time=3.0)
        spread = VGroup(*[crack(pt(0, 0.8), 1.6, C_RED, seed=k).rotate(k * TAU / 6, about_point=ORIGIN)
                          for k in range(6)])
        self.play(LaggedStart(*[Create(c) for c in spread], lag_ratio=0.15), run_time=2.0)
        cap = T("NOW, LOOK FOR THE CRACKS.", 48, C_GOLD, 12).to_edge(DOWN, buff=0.6)
        self.play(Write(cap), run_time=1.5)
        self.wait(2.0)
