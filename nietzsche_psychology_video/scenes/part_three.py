import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.base import *


class PartThreeIntro(NarratedScene):
    """Script 16:40 - 17:28."""

    def build(self):
        self.part_card(2)
        p = Person(C_GRAY, 2.6).move_to(DOWN * 0.4)
        m = mask_for(p, True)
        vil = T("VILLAIN", 34, C_GRAY).move_to(LEFT * 4.5 + UP * 0.8)
        vic = T("VICTIM", 34, C_GRAY).move_to(RIGHT * 4.5 + UP * 0.8)
        s1 = Line(vil.get_left(), vil.get_right(), color=C_RED, stroke_width=5)
        s2 = Line(vic.get_left(), vic.get_right(), color=C_RED, stroke_width=5)
        hum = T("HUMAN", 48, C_GOLD).move_to(UP * 2.6)
        self.say("By now, something in you has shifted. You don't just see people. You read them. "
                 "Not as villains, not as victims, but as humans trying to survive with masks they didn't even choose.",
                 B(FadeIn(p), FadeIn(m), rt=1.2),
                 B(FadeIn(vil), FadeIn(vic), Create(s1), Create(s2), rt=1.5),
                 B(Write(hum), rt=1.5))
        self.clear(0.8)
        cn, ca = chain(["BEHAVIOR", "BELIEF", "WOUND"], [C_CYAN, C_GOLD, C_RED], w=3.6, size=30, direction=DOWN, buff=0.6)
        self.say("But we're not done yet. Because behind every behavior is a belief. And behind every belief is a wound.",
                 B(chain_anim(cn, ca), rt=5.0))
        self.clear(0.8)
        rings = VGroup(Circle(radius=2.6, color=C_CYAN, stroke_width=3),
                       Circle(radius=1.7, color=C_GOLD, stroke_width=3),
                       Circle(radius=0.8, color=C_RED, stroke_width=3).set_fill(C_RED, 0.2))
        tags = VGroup(T("SURFACE", 20, C_CYAN).move_to(UP * 2.9), T("BELIEF", 20, C_GOLD).move_to(UP * 1.45 + RIGHT * 2.6),
                      T("SOUL", 22, C_RED).move_to(ORIGIN))
        self.say("This final part is about learning to recognize the soul. "
                 "The deep story that hides underneath the surface of everyone you meet.",
                 B(LaggedStart(*[Create(r_) for r_ in rings], lag_ratio=0.5), rt=3.0),
                 B(FadeIn(tags), rt=1.0))
        self.clear(0.8)
        a = node("PATTERNS", C_CYAN, 30, 3.6)
        b = node("WHERE THEY COME FROM", C_GOLD, 30, 5.2)
        grp = VGroup(a, b).arrange(RIGHT, buff=1.4)
        ar = Arrow(a.get_right(), b.get_left(), color=C_GRAY, buff=0.1)
        self.say("Nietzsche didn't just expose people's patterns. He illuminated where those patterns come from. "
                 "Let's finish what we started.",
                 B(FadeIn(a), rt=1.0), B(GrowArrow(ar), FadeIn(b), rt=1.2), B(Circumscribe(b, color=C_GOLD), rt=1.5))


class Truth13(NarratedScene):
    """Script 17:28 - 18:52. People speak from pain."""

    def build(self):
        chip = self.chip(13, C_RED)
        up_band = RoundedRectangle(width=11.8, height=1.9, corner_radius=0.2, color=C_GRAY, stroke_width=2).move_to(UP * 2.0)
        lo_band = RoundedRectangle(width=11.8, height=2.8, corner_radius=0.2, color=C_GRAY, stroke_width=2).move_to(DOWN * 1.2)
        ul = T("WHAT THEY SAY", 20, C_CYAN).move_to(up_band.get_corner(UL) + RIGHT * 1.3 + DOWN * 0.3)
        ll = T("WHAT THEY MAY BE PROTECTING", 20, C_RED).move_to(lo_band.get_corner(UL) + RIGHT * 2.3 + DOWN * 0.3)
        bub = bubble("I DON'T BELIEVE IN LOVE.\nIT'S JUST A FANTASY.", C_TEXT, 26, 5.2).move_to(up_band.get_center() + DOWN * 0.1)
        self.say("Thirteen. No one speaks from logic. They speak from pain. You might think that people are rational. "
                 "That they argue based on facts, make decisions based on reason. But Nietzsche believed otherwise. "
                 "He believed that underneath every logical argument is an emotional wound.",
                 B(FadeIn(up_band), FadeIn(ul), Write(bub), rt=2.0),
                 B(FadeIn(lo_band), FadeIn(ll), rt=1.0))
        cn, ca = chain(["Past disappointment", "Fear of vulnerability", "Belief that love is unsafe"],
                       [C_RED, C_GOLD, C_TEXT], w=3.2, size=22)
        VGroup(cn, ca).move_to(lo_band.get_center() + DOWN * 0.2)
        shieldband = RoundedRectangle(width=11.4, height=2.4, corner_radius=0.2, color=C_CYAN, stroke_width=4)
        shieldband.set_fill(C_CYAN, 0.85).move_to(lo_band).shift(DOWN * 0.1)
        sl = T("DEFENSE", 36, C_BG).move_to(shieldband)
        self.add(cn, ca)
        cn.set_opacity(0)
        ca.set_opacity(0)
        self.say("A person might say, I don't believe in love. It's just a fantasy. But listen closely. They're not stating a fact. "
                 "They're protecting a pain. People form their views based on what hurt them, then justify those views with logic.",
                 B(FadeIn(shieldband), FadeIn(sl), rt=1.2),
                 B(FadeOut(sl), shieldband.animate.set_fill(C_CYAN, 0.04).set_stroke(C_CYAN, 2, 0.3),
                   cn.animate.set_opacity(1), ca.animate.set_opacity(1), rt=2.5))
        self.clear(0.8, keep=[chip])
        qs = VGroup(T("WHAT BROKE THEM?", 40, C_GOLD), T("WHAT SCARED THEM?", 40, C_GOLD),
                    T("WHAT DO THEY NEVER WANT TO FEEL AGAIN?", 40, C_GOLD, 12)).arrange(DOWN, buff=0.6)
        self.say("So when you want to understand someone's worldview, don't just ask what they believe. Ask what broke them. "
                 "Ask what scared them. Ask what they never want to feel again.",
                 B(LaggedStart(*[FadeIn(q_, shift=UP * 0.2) for q_ in qs], lag_ratio=1.0), rt=5.0))
        a = T("WHY ARE THEY SAYING THIS?", 40, C_GRAY, 12).move_to(UP * 3.0)
        b = T("WHAT ARE THEY AFRAID OF REPEATING?", 40, C_TEXT, 12).move_to(UP * 3.0)
        self.say("This changes everything. It shifts your focus from why are they saying this, to what are they afraid of repeating?",
                 B(FadeOut(qs), FadeIn(a), rt=1.0), B(ReplacementTransform(a, b), rt=1.8))
        self.clear(0.8, keep=[chip])
        r1n, r1a = chain(["THEIR OPINIONS", "ARE DEFENSES"], [C_TEXT, C_CYAN], w=4.6, size=26)
        r2n, r2a = chain(["THEIR ARGUMENTS", "ARE SHIELDS"], [C_TEXT, C_CYAN], w=4.6, size=26)
        VGroup(r1n, r1a).move_to(UP * 1.4)
        VGroup(r2n, r2a).move_to(DOWN * 0.4)
        end = T("STOP REACTING. START UNDERSTANDING.", 38, C_GOLD, 12).to_edge(DOWN, buff=0.9)
        self.say("And suddenly, their opinions aren't threats. They're defenses. Their arguments aren't attacks. They're shields. "
                 "And when you see that, you stop reacting. You start understanding.",
                 B(chain_anim(r1n, r1a), rt=2.0), B(chain_anim(r2n, r2a), rt=2.0), B(Write(end), rt=1.5))


class Truth14(NarratedScene):
    """Script 18:52 - 20:07. Reaction to weakness."""

    def build(self):
        chip = self.chip(14, C_RED)
        strong = Person(C_GRAY, 3.0).move_to(LEFT * 3.5 + DOWN * 0.5)
        weak = Person(C_GRAY, 2.2).move_to(RIGHT * 3.5 + DOWN * 0.9)
        obj = Square(0.4, color=C_GOLD, stroke_width=3).set_fill(C_GOLD, 0.5).move_to(RIGHT * 2.6 + DOWN * 0.1)
        self.say("Fourteen. How someone reacts to weakness reveals their power. Want to truly see someone's character? "
                 "Don't watch how they treat powerful people. Watch how they treat someone who can't fight back.",
                 B(FadeIn(strong), FadeIn(weak), FadeIn(obj), rt=1.2),
                 B(obj.animate.shift(DOWN * 1.2).rotate(0.8), rt=1.0))
        self.clear(0.8, keep=[chip])
        root = node("VULNERABILITY", C_GOLD, 26, 3.6).move_to(LEFT * 4.6)
        pa = node("Mockery or punishment", C_RED, 24, 4.2).move_to(RIGHT * 2.8 + UP * 1.5)
        pb = node("Patience and assistance", C_TEAL, 24, 4.2).move_to(RIGHT * 2.8 + DOWN * 1.5)
        ta = T("PATH A", 22, C_RED).next_to(pa, UP, buff=0.15)
        tb = T("PATH B", 22, C_TEAL).next_to(pb, UP, buff=0.15)
        aa = Arrow(root.get_right(), pa.get_left(), color=C_RED, buff=0.1)
        ab = Arrow(root.get_right(), pb.get_left(), color=C_TEAL, buff=0.1)
        self.say("Nietzsche believed that real strength isn't proven through domination. It's revealed through restraint. "
                 "If someone mocks vulnerability, they're afraid of their own. If someone punishes mistakes, they likely weren't allowed to make any. "
                 "If someone always wins but leaves others bleeding, they're still at war with themselves.",
                 B(FadeIn(root), rt=1.0),
                 B(GrowArrow(aa), FadeIn(pa), FadeIn(ta), rt=1.5),
                 B(GrowArrow(ab), FadeIn(pb), FadeIn(tb), rt=1.5))
        cap = T("STRENGTH IS ALSO SHOWN THROUGH RESTRAINT.", 36, C_GOLD, 12).to_edge(DOWN, buff=0.7)
        self.say("But the person who can witness weakness without judgment, who can sit with sadness without running away, "
                 "who can forgive what they could have punished, that's someone who is no longer ruled by the past. "
                 "They don't need to prove anything, because they've already won the inner war.",
                 B(FadeOut(VGroup(aa, pa, ta)), rt=1.0),
                 B(Circumscribe(pb, color=C_GOLD), rt=1.5), B(Write(cap), rt=1.8))
        self.clear(0.8, keep=[chip])
        strong = Person(C_GRAY, 3.0).move_to(LEFT * 3.5 + DOWN * 0.5)
        weak = Person(C_GRAY, 2.2).move_to(RIGHT * 1.5 + DOWN * 0.9)
        obj = Square(0.4, color=C_GOLD, stroke_width=3).set_fill(C_GOLD, 0.5).move_to(RIGHT * 1.0 + DOWN * 1.3)
        self.say("So if you want to read someone, give them a moment where compassion is an option. "
                 "What they do in that moment will show you who they are. Not just who they pretend to be.",
                 B(FadeIn(strong), FadeIn(weak), FadeIn(obj), rt=1.2),
                 B(strong.animate.shift(RIGHT * 2.8), rt=1.5),
                 B(obj.animate.move_to(RIGHT * 1.6 + DOWN * 0.3), rt=1.2))


class Truth15(NarratedScene):
    """Script 20:07 - 21:27. Fear of being forgotten."""

    def build(self):
        chip = self.chip(15, C_RED)
        p = Person(C_GRAY, 1.8).move_to(DOWN * 1.2)
        spot = spotlight(pt(0, 3.4), -2.1, 1.5)
        self.say("Fifteen. When someone fears being forgotten, they chase attention. Ever met someone who always needs to be seen? "
                 "Every room they enter, every story they tell, every outfit they wear screams, notice me.",
                 B(FadeIn(p), rt=1.0), B(FadeIn(spot), rt=0.8),
                 B(Wiggle(p, scale_value=1.15, rotation_angle=0.03 * TAU), rt=1.5))
        self.say("At first glance, it looks like confidence. But Nietzsche saw through it.",
                 B(FadeOut(spot), rt=0.8), B(Indicate(p), rt=1.0))
        spots = VGroup(*[spotlight(pt(x, 3.4), -2.1, 0.9, op=0.12) for x in (-5, -3, 3, 5)])
        hrt = heart(0.5, C_RED).move_to(p.get_center())
        self.say("He believed that the hunger for attention often comes from a deeper fear. The fear of being invisible. "
                 "Of being erased. Of living and dying without leaving a mark. So people create noise. "
                 "Not because they love it, but because they can't bear the silence.",
                 B(LaggedStart(*[FadeIn(s_) for s_ in spots], lag_ratio=0.3), rt=2.0),
                 B(FadeIn(hrt, scale=0.5), rt=1.2), B(Indicate(hrt, color=C_RED), rt=1.2))
        self.clear(0.8, keep=[chip])
        cn, ca = chain(["ATTENTION", "THE NEED TO FEEL SEEN", "THE DESIRE TO MATTER"], [C_GOLD, C_TEXT, C_RED],
                       w=4.8, size=28, direction=DOWN, buff=0.55)
        self.say("The child who was ignored becomes the adult who overcompensates. And instead of asking for love directly, "
                 "they demand it indirectly, through performance, drama, or chaos.",
                 B(chain_anim(cn, ca), rt=5.0))
        self.clear(0.8, keep=[chip])
        a = Person(C_GRAY, 2.2).move_to(LEFT * 1.2 + DOWN * 0.8)
        b = Person(C_TEAL, 2.2).move_to(RIGHT * 4.5 + DOWN * 0.8)
        h2 = heart(0.4, C_RED).move_to(a.get_center())
        cap = T("SOMETIMES, ATTENTION IS A CRY.", 38, C_GOLD, 12).to_edge(UP, buff=1.0)
        self.say("So when you see someone who's too much, don't be quick to judge. "
                 "Ask what they're afraid will happen if they're not enough. Because sometimes, attention isn't vanity. It's a cry.",
                 B(FadeIn(a), FadeIn(h2), rt=1.0),
                 B(FadeIn(b), rt=0.8),
                 B(b.animate.move_to(RIGHT * 0.9 + DOWN * 0.8), rt=1.5),
                 B(Write(cap), rt=1.5))
