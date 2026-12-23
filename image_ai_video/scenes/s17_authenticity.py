from scenes.common import *


class S17Authenticity(BaseScene):
    """Is this photo real? Provenance, watermarks, and healthy skepticism."""

    def construct(self):
        card = title_card(15, "Is This Photo Real?", "Provenance in the age of AI edits", AMBER)
        self.narrate(
            "All of this raises a serious question. If AI can put a suit on anyone, or a phone in any hand, how do we "
            "know which photos are real?",
            [FadeIn(card, shift=UP * 0.3)],
            [],
        )
        tag = section_tag(15, "Authenticity", AMBER)
        self.play(FadeOut(card), FadeIn(tag), run_time=0.7)

        ph = photo("person_suit.jpg", 4.2, AMBER).shift(LEFT * 3.4 + DOWN * 0.2)
        qm = chip("Real photo?", AMBER, 28).next_to(ph, UP, buff=0.25)
        self.narrate(
            "Look at this image. Nothing about it screams edited. The honest answer is that you often can't tell just "
            "by looking, and neither can detection tools, at least not reliably.",
            [FadeIn(ph), FadeIn(qm, shift=DOWN * 0.2)],
            [Indicate(ph.frame, color=AMBER, scale_factor=1.03)],
        )

        chain = VGroup(chip("Captured: camera", MINT, 20), chip("Edited: AI tool", VIOLET, 20),
                       chip("Exported: app", BLUE, 20)).arrange(DOWN, buff=0.45)
        cred = VGroup(T("Content Credentials (C2PA)", 26, INK, BOLD), chain).arrange(DOWN, buff=0.4)
        cred.shift(RIGHT * 3.0 + UP * 0.6)
        links = VGroup(*[Arrow(chain[i].get_bottom(), chain[i + 1].get_top(), buff=0.05, color=MUTED, stroke_width=2.5)
                         for i in range(2)])
        wm = VGroup(T("Invisible watermarks", 24, INK, BOLD), T("e.g. Google's SynthID", 20, MUTED)).arrange(DOWN, buff=0.1)
        wm.next_to(cred, DOWN, buff=0.6)
        dots = VGroup(*[Dot(ipt(ph, u, v), radius=0.025, color=AMBER).set_opacity(0.6)
                        for u, v in np.random.default_rng(2).uniform(0.05, 0.95, (60, 2))])
        self.narrate(
            "The industry's main answer is provenance. Standards like C2PA attach signed content credentials to an "
            "image: where it was captured, which tools edited it, and when. Some AI image tools add these automatically. "
            "Others embed invisible watermarks into the pixels themselves, like Google's SynthID.",
            [FadeIn(cred[0])],
            [LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in chain], lag_ratio=0.3), FadeIn(links)],
            [FadeIn(wm, shift=UP * 0.2), FadeIn(dots, lag_ratio=0.02)],
        )
        caveat = chip("Metadata can be stripped. Screenshots lose it. No label ≠ real.", CORAL, 22).to_edge(DOWN, buff=0.55)
        self.narrate(
            "But these aren't magic. Metadata can be stripped, a screenshot throws it away, and plenty of tools add "
            "nothing. So a missing label never proves a photo is real.",
            [FadeIn(caveat, shift=UP * 0.2)],
            [Indicate(caveat, color=CORAL, scale_factor=1.04)],
        )
        self.wipe(keep=[tag])

        habits = checklist(["Check where the image first appeared", "Look for content credentials when available",
                            "Reverse image search for the original", "Be extra careful with images that provoke strong emotion"],
                           AMBER, 26, "→", 0.35)
        self.narrate(
            "The best defense is a habit. Check where an image first appeared. Look for credentials when they exist. "
            "Run a reverse image search to find the original. And slow down most when an image makes you angry or "
            "excited, because that's exactly what fakes are designed to do.",
            *[[FadeIn(h, shift=RIGHT * 0.2)] for h in habits],
        )
        self.wipe(1.0)
