from scenes.common import *


class S16Failures(BaseScene):
    """Where vision models break, and why."""

    def construct(self):
        card = title_card(14, "Where It Breaks", "Hallucinations, miscounts, and broken edits", CORAL)
        self.narrate(
            "We've seen what these systems can do. Now let's be honest about where they break, because knowing the "
            "failure modes is what makes you a smart user.",
            [FadeIn(card, shift=UP * 0.3)],
            [],
        )
        tag = section_tag(14, "Failure modes", CORAL)
        self.play(FadeOut(card), FadeIn(tag), run_time=0.7)

        h = 2.5
        p1 = photo("kitchen.jpg", h, CORAL)
        p2 = photo("landscape.jpg", h, CORAL)
        p3 = photo("receipt.jpg", h, CORAL)
        p4 = photo("person_hand_phone.jpg", h, CORAL)
        grid = Group(p1, p2, p3, p4).arrange_in_grid(2, 2, buff=(0.9, 1.0)).shift(DOWN * 0.1)
        claims = [("\"5 cups\"", "miscount"), ("\"a dog by the lake\"", "hallucination"),
                  ("\"water: 1,060\"", "misread text"), ("check the fingers", "edit artifact")]
        caps = VGroup(*[VGroup(T(c, 20, INK), T(k.upper(), 16, CORAL, BOLD)).arrange(RIGHT, buff=0.25).next_to(p, DOWN, buff=0.12)
                        for (c, k), p in zip(claims, grid)])
        km = META["kitchen"]
        o1 = VGroup(*[ibox(p1, b, CORAL, stroke=2) for b in km["cups_table"]], ibox(p1, km["cup_held"], CORAL, stroke=2))
        ghost = DashedVMobject(Rectangle(width=0.5, height=0.32, color=CORAL, stroke_width=3), num_dashes=16)
        ghost.move_to(ipt(p2, 0.55, 0.72))
        q = T("?", 26, CORAL, BOLD).next_to(ghost, UP, buff=0.05)
        rl = META["receipt"]["lines"][5]["box"]
        o3 = ibox(p3, rl, CORAL, stroke=2.5)
        hp = ipt(p4, *META["person_empty_hand"]["hand"])
        o4 = Circle(0.32, color=CORAL, stroke_width=3).move_to(hp)
        self.narrate(
            "Four classic failures. Miscounting: four cups becomes five. Hallucination: describing a dog by the lake when "
            "there's no dog at all. Misreading text: a blurry zero turns into a six. And editing artifacts, especially "
            "around hands and fingers.",
            [FadeIn(grid, lag_ratio=0.15)],
            [Create(o1), FadeIn(caps[0])],
            [Create(ghost), FadeIn(q), FadeIn(caps[1])],
            [Create(o3), FadeIn(caps[2])],
            [Create(o4), FadeIn(caps[3])],
        )
        self.wipe(keep=[tag])

        why = VGroup(
            VGroup(chip("Why?", CORAL, 30)),
            T("These models generate the most plausible answer.", 30, INK),
            T("Plausible is not the same as verified.", 30, CORAL, BOLD),
        ).arrange(DOWN, buff=0.4).shift(UP * 1.2)
        tips = checklist(["Ask it to point out where it sees something", "Crop and zoom for small details",
                          "Double check counts, numbers, and text", "Inspect edits at full size"], MINT, 24, "✓", 0.25)
        tips.next_to(why, DOWN, buff=0.7)
        self.narrate(
            "Why does this happen? These models are trained to produce the most plausible answer given what they see. "
            "Plausible is not the same as verified. So treat the output like a smart colleague's first take. Ask where "
            "it sees something, crop for small details, double check counts and numbers, and inspect edits at full size.",
            [FadeIn(why[0], scale=0.7), FadeIn(why[1])],
            [FadeIn(why[2], shift=UP * 0.2)],
            W(2, [LaggedStart(*[FadeIn(t, shift=RIGHT * 0.2) for t in tips], lag_ratio=0.25)]),
        )
        self.wipe(1.0)
