import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.base import *


class Truth10(NarratedScene):
    """Script 11:56 - 12:51. Exaggeration."""

    def build(self):
        chip = self.chip(10, C_GOLD)
        b1 = bubble("I NEVER CARE\nWHAT ANYONE THINKS.", C_TEXT, 26, 3.8).move_to(LEFT * 3.6 + UP * 0.8)
        b2 = bubble("I AM ALWAYS\nHAPPY.", C_TEXT, 26, 3.0).move_to(RIGHT * 3.6 + UP * 0.8)
        self.say("Exaggeration reveals the hidden truth. This one is subtle but powerful. And once you see it, you can't unsee it. "
                 "Ten. People betray themselves through exaggeration.",
                 B(FadeIn(b1, shift=UP * 0.2), FadeIn(b2, shift=UP * 0.2), rt=1.5))
        d1 = T("?", 60, C_RED).move_to(b1.get_center() + DOWN * 1.7)
        d2 = T("?", 60, C_RED).move_to(b2.get_center() + DOWN * 1.7)
        self.say("Someone who constantly says, I don't care what anyone thinks, likely cares deeply. "
                 "Someone who claims, I'm always happy, likely isn't. Exaggeration is a tell. It's the ego trying to drown out doubt.",
                 B(FadeIn(d1), FadeIn(d2), rt=0.8),
                 B(b1.animate.scale(1.5), b2.animate.scale(1.5), rt=2.0))
        self.clear(0.8, keep=[chip])
        bars = VGroup(*[Rectangle(width=0.5, height=h, color=C_GOLD, fill_opacity=0.9, stroke_width=0)
                        for h in (0.6, 1.0, 1.5, 2.1, 2.8, 3.5)]).arrange(RIGHT, buff=0.15, aligned_edge=DOWN)
        bars.move_to(LEFT * 3 + UP * 0.2)
        quiet = Rectangle(width=0.35, height=0.4, color=C_CYAN, fill_opacity=0.9, stroke_width=0)
        quiet.move_to(RIGHT * 3 + DOWN * 0.8)
        lb = T("LOUD", 28, C_GOLD).next_to(bars, DOWN, buff=0.3)
        lq = T("QUIET SIGNAL", 28, C_CYAN).next_to(quiet, DOWN, buff=0.3)
        q = T("WHAT IS THE EXAGGERATION TRYING TO SILENCE?", 34, C_GOLD, 12).to_edge(DOWN, buff=0.5)
        self.say("Nietzsche believed that extremism in any direction is a form of imbalance, not strength. "
                 "So when someone's statements sound too absolute, don't believe the content. Read the insecurity underneath.",
                 B(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.2), rt=2.5),
                 B(FadeIn(quiet), FadeIn(lb), FadeIn(lq), rt=1.0))
        self.say("Exaggeration is volume. The question is, what are they trying to silence?",
                 B(Write(q), rt=2.0))


class Truth11(NarratedScene):
    """Script 12:51 - 13:58. Control masks inner chaos."""

    def build(self):
        chip = self.chip(11, C_GOLD)
        grid = VGroup(*[Square(0.8, color=C_CYAN, stroke_width=3) for _ in range(12)]).arrange_in_grid(3, 4, buff=0.15)
        grid.move_to(LEFT * 3.2 + DOWN * 0.2)
        rng = np.random.default_rng(11)

        def blob_points():
            return [pt(2.5 + 1.3 * np.cos(a) * rng.uniform(0.5, 1.2), -0.2 + 1.3 * np.sin(a) * rng.uniform(0.5, 1.2))
                    for a in np.linspace(0, TAU, 8, endpoint=False)]

        blob = Polygon(*blob_points(), color=C_RED, stroke_width=3).set_fill(C_RED, 0.25)
        self.say("The desire for control masks inner chaos. Control. We seek it everywhere. In our jobs, our relationships, our routines. "
                 "But some people crave it to the point of obsession. And that's a sign. Eleven. Those who seek control often fear inner chaos.",
                 B(LaggedStart(*[FadeIn(s_) for s_ in grid], lag_ratio=0.1), rt=2.0),
                 B(FadeIn(blob), rt=1.0))
        orig = {i: grid[i].copy() for i in (4, 1, 6, 9)}
        moved = {i: grid[i].copy().shift(RIGHT * 0.2 + UP * 0.15).rotate(0.25) for i in orig}
        new_blob = Polygon(*blob_points(), color=C_RED, stroke_width=3).set_fill(C_RED, 0.25)
        self.say("Nietzsche saw this clearly. When the inner world is disordered, the outer world must be managed obsessively. "
                 "If someone micromanages every detail, if they can't handle change, if they dominate people to feel powerful, "
                 "it's not because they're strong. It's because something inside them feels out of control.",
                 B(Transform(grid[4], moved[4]), rt=0.8),
                 B(Transform(grid[4], orig[4]), rt=0.6),
                 B(LaggedStart(*[Transform(grid[i], moved[i]) for i in (4, 1, 6, 9)], lag_ratio=0.3), rt=1.5),
                 B(Transform(blob, new_blob), rt=1.5))
        self.clear(0.8, keep=[chip])
        left = VGroup(T("OUTER CONTROL", 32, C_CYAN),
                      T("Rigid routines", 26, C_TEXT, weight=NORMAL),
                      T("Micromanagement", 26, C_TEXT, weight=NORMAL),
                      T("Resistance to change", 26, C_TEXT, weight=NORMAL)).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        right = VGroup(T("POSSIBLE INNER FEAR", 32, C_RED),
                       T("Uncertainty", 26, C_TEXT, weight=NORMAL),
                       T("Loss of control", 26, C_TEXT, weight=NORMAL),
                       T("Fear of things falling apart", 26, C_TEXT, weight=NORMAL)).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        left.move_to(LEFT * 3.5)
        right.move_to(RIGHT * 3.5)
        div = Line(UP * 2, DOWN * 2, color=C_GRAY)
        self.say("So instead of fearing the controlling person, see them for what they are. "
                 "Someone terrified that the moment they let go, it will all fall apart. "
                 "The stricter the outer shell, the more fragile the inner self.",
                 B(FadeIn(left, shift=RIGHT * 0.3), Create(div), rt=2.0),
                 B(FadeIn(right, shift=LEFT * 0.3), rt=2.0))
        self.clear(0.8, keep=[chip])
        g2 = VGroup(*[Square(0.8, color=C_CYAN, stroke_width=3) for _ in range(12)]).arrange_in_grid(3, 4, buff=0.15)
        relaxed = g2.copy()
        for k, s_ in enumerate(relaxed):
            s_.shift(pt(0.1 * np.sin(k * 2.1), 0.1 * np.cos(k * 1.7))).rotate(0.12 * np.sin(k * 1.3))
        self.play(FadeIn(g2), run_time=1.0)
        self.play(Transform(g2, relaxed), run_time=2.5)
        cap = T("FLEXIBILITY IS NOT FALLING APART.", 32, C_TEAL, 11).to_edge(DOWN, buff=0.8)
        self.play(Write(cap), run_time=1.2)
        self.wait(1.5)


class Truth12(NarratedScene):
    """Script 13:56 - 15:00. Performance hides emptiness."""

    def build(self):
        chip = self.chip(12, C_GOLD)
        p = Person(C_GRAY, 2.4).move_to(DOWN * 0.2)
        small = p.copy().scale(0.55).move_to(DOWN * 0.2)
        orig = p.copy()
        cap = T("THE LOUDER THE PERFORMANCE, THE EMPTIER THE CORE", 32, C_GOLD, 12).to_edge(DOWN, buff=0.6)
        self.say("Performance is emptiness in disguise. This is one of Nietzsche's most haunting insights, "
                 "and it applies more today than ever. Twelve. The louder the performance, the emptier the core.",
                 B(FadeIn(p), rt=1.0), B(Write(cap), rt=2.0))
        rng = np.random.default_rng(12)
        notes = VGroup()
        for k in range(16):
            ang = k * TAU / 16
            x, y = 4.6 * np.cos(ang) * rng.uniform(0.7, 1.1), 2.5 * np.sin(ang) * rng.uniform(0.8, 1.1)
            kind = k % 3
            if kind == 0:
                ob = VGroup(Circle(radius=0.3, color=C_RED).set_fill(C_RED, 0.9), T(str(rng.integers(2, 99)), 20, C_TEXT))
                ob[1].move_to(ob[0])
            elif kind == 1:
                ob = heart(0.5, C_RED)
            else:
                ob = star(0.3, C_GOLD)
            notes.add(ob.move_to(pt(x, y)))
        self.say("Look at social media. The endless look at me energy. The perfect poses. The constant updates. The curated identity. "
                 "Nietzsche didn't see this as strength. He saw it as desperation.",
                 B(LaggedStart(*[FadeIn(n_, scale=0.5) for n_ in notes], lag_ratio=0.15), Transform(p, small), rt=5.0))
        self.say("When someone is constantly performing, it's because they don't believe they'll be seen or loved without it. "
                 "So they create noise. Color. Drama. But the person who truly knows themselves doesn't need to be watched. They're already whole.",
                 B(LaggedStart(*[FadeOut(n_) for n_ in notes], lag_ratio=0.1), rt=3.0),
                 B(Transform(p, orig), rt=1.5))
        halo = Circle(radius=1.9, color=C_GOLD, stroke_width=3).move_to(p)
        cap2 = T("A PERFORMANCE IS NOT THE SAME AS SELF-WORTH.", 34, C_GOLD, 12).to_edge(DOWN, buff=0.6)
        self.say("So when someone's life looks like a performance, remember this. It's not a show of power. It's a whisper of need.",
                 B(Create(halo), rt=1.2), B(ReplacementTransform(cap, cap2), rt=1.5))


class PartTwoOutro(NarratedScene):
    """Script 15:00 - 16:40. Putting it together, transition to Part Three."""

    def build(self):
        names = ["fear", "mirror", "shield", "silence", "grid", "heart"]
        labels = ["FEAR", "PROJECTION", "SHIELD", "EXAGGERATION", "CONTROL", "PERFORMANCE"]
        center = Person(C_GRAY, 2.2)
        icons = VGroup()
        lines = VGroup()
        tags = VGroup()
        for i, n in enumerate(names):
            d = pt(np.cos(PI / 2 - i * TAU / 6), np.sin(PI / 2 - i * TAU / 6))
            ic = icon(n, 0.9).move_to(pt(d[0] * 4.2, d[1] * 2.6))
            icons.add(ic)
            lines.add(Line(ORIGIN, ic.get_center() * 0.82, color=C_GRAY, stroke_width=2))
            tags.add(T(labels[i], 18, C_GRAY).next_to(ic, DOWN, buff=0.1))
        self.say("Putting it together. You're probably starting to feel it now. The shift. "
                 "You walk into a room, and suddenly the patterns speak louder than the words. "
                 "You see someone interrupting constantly, and realize they're terrified of being forgotten. "
                 "You see someone who boasts endlessly, and sense their invisible wound. "
                 "You're not reading minds. You're reading the mask. And Nietzsche gave you the flashlight.",
                 B(FadeIn(center), rt=1.0),
                 B(LaggedStart(*[FadeIn(i_, scale=0.6) for i_ in icons], lag_ratio=0.3), FadeIn(tags), Create(lines), rt=4.0))
        new_lines = VGroup(*[Line(ORIGIN, ic.get_center() * 0.45, color=C_GRAY, stroke_width=2) for ic in icons])
        inner = Person(C_GOLD, 1.0).move_to(center.get_center() + DOWN * 0.2)
        self.say("This isn't just a skill. It's a responsibility. Because once you learn to see people clearly, you can't unsee it. "
                 "And you'll begin to understand that most people are suffering quietly behind polished smiles. "
                 "Reading them is not about gaining leverage. It's about offering grace.",
                 B(*[ic.animate.scale(0.8).move_to(ic.get_center() * 0.5) for ic in icons],
                   FadeOut(tags), Transform(lines, new_lines), rt=3.0),
                 B(center.animate.set_opacity(0.2), FadeIn(inner), rt=2.0))
        cap = T("BEHIND EVERY BEHAVIOR, THERE MAY BE A STORY.", 36, C_GOLD, 12).to_edge(DOWN, buff=0.6)
        self.say("When you see the child behind the critic, the fear behind the bully, the guilt behind the arrogance, "
                 "you don't become weaker. You become unshakable.",
                 B(Write(cap), rt=2.0), B(Indicate(inner, color=C_GOLD), rt=1.5))
        self.say("Want more? If this part of the video opened your eyes, wait until the final part. "
                 "Because in part three, we strip away the final layer. "
                 "We'll explore how people's deepest childhood wounds show up in their adult personalities. "
                 "How their envy, their silence, their need to be remembered all reveal their soul. "
                 "You'll learn the final six truths that make you see people with absolute clarity. "
                 "But more importantly, you'll understand yourself.",
                 B(Circumscribe(inner, color=C_GOLD), rt=2.0))
