from scenes.common import *


class S18Conclusion(BaseScene):
    """Limitations, responsible use, montage, and the closing line."""

    def construct(self):
        card = title_card(16, "What to Remember", "Limits, responsibility, and what's next", CYAN)
        self.narrate(
            "Let's bring it all home.",
            [FadeIn(card, shift=UP * 0.3)],
        )
        self.play(FadeOut(card), run_time=0.6)

        rem = VGroup(*[VGroup(T(f"{i + 1}", 30, CYAN, BOLD), T(t, 28)).arrange(RIGHT, buff=0.35) for i, t in enumerate([
            "AI does not see exactly like humans.",
            "AI can misunderstand images.",
            "Small details and text are hard to read.",
            "Generated edits can contain inconsistencies.",
            "AI images are not automatically authentic photos.",
        ])]).arrange(DOWN, aligned_edge=LEFT, buff=0.38)
        self.narrate(
            "Five things to remember. AI does not see exactly like we do. It can misunderstand images. Small details "
            "and text are genuinely hard. Generated edits can hide inconsistencies. And an AI generated image should "
            "never automatically be treated as an authentic photograph.",
            *[[FadeIn(r, shift=RIGHT * 0.3)] for r in rem],
        )
        self.wipe()

        resp = VGroup(chip("Get consent before editing someone's photo", MINT, 26),
                      chip("Never use edits to impersonate or deceive", MINT, 26),
                      chip("Respect people's privacy", MINT, 26),
                      chip("Disclose AI-generated or heavily edited images", MINT, 26)).arrange(DOWN, buff=0.35)
        head = T("Use it responsibly", 40, INK, BOLD).next_to(resp, UP, buff=0.55)
        self.narrate(
            "And use it responsibly. Get consent before editing another person's photo. Never use edits to impersonate "
            "or deceive anyone. Respect people's privacy. And disclose AI generated or substantially edited images "
            "when it matters.",
            [FadeIn(head)],
            *[[FadeIn(r, shift=UP * 0.2)] for r in resp],
        )
        self.wipe()

        h = 2.15
        tiles = Group(photo("person.jpg", h), photo("kitchen.jpg", h), photo("person_transparent.jpg", h),
                      photo("person_suit.jpg", h), photo("person_hand_flowers.jpg", h), photo("person_night.jpg", h))
        tiles.arrange_in_grid(2, 3, buff=(0.35, 0.65)).shift(DOWN * 0.1)
        labs = ["understanding", "detection", "background removal", "clothing edit", "object insertion", "generation"]
        tl = VGroup(*[T(l, 18, MUTED).next_to(t, DOWN, buff=0.08) for l, t in zip(labs, tiles)])
        km = META["kitchen"]
        boxes = VGroup(*[ibox(tiles[1], b, CYAN, stroke=2) for b in km["cups_table"]])
        self.narrate(
            "From pixels, to features, to visual tokens, to attention, to language. And from masks, to noise, to brand "
            "new pixels. Understanding, detection, background removal, clothing edits, object insertion, and full "
            "image generation, all built on the same foundation.",
            [LaggedStart(*[FadeIn(t, scale=0.9) for t in tiles[:3]], lag_ratio=0.2), FadeIn(tl[:3])],
            [Create(boxes)],
            [LaggedStart(*[FadeIn(t, scale=0.9) for t in tiles[3:]], lag_ratio=0.2), FadeIn(tl[3:])],
            [LaggedStart(*[Indicate(t.frame, color=CYAN) for t in tiles], lag_ratio=0.1)],
        )
        self.wipe()

        l1 = T("AI is no longer just learning", 46, INK)
        l2 = T("to understand what we say.", 46, INK)
        l3 = T("It is learning to understand", 46, CYAN, BOLD)
        l4 = T("what we show it.", 46, CYAN, BOLD)
        quote = VGroup(VGroup(l1, l2).arrange(DOWN, buff=0.2), VGroup(l3, l4).arrange(DOWN, buff=0.2)).arrange(DOWN, buff=0.55)
        self.narrate(
            "AI is no longer just learning to understand what we say. It is learning to understand what we show it.",
            [FadeIn(quote[0], shift=UP * 0.2)],
            W(1.3, [FadeIn(quote[1], shift=UP * 0.2)]),
        )
        self.beat(1.0)

        cta = VGroup(chip("LIKE", CYAN, 34), chip("SUBSCRIBE", PINK, 34), chip("SHARE", VIOLET, 34)).arrange(RIGHT, buff=0.5)
        cta.next_to(quote, DOWN, buff=0.8)
        self.narrate(
            "If this helped you see how it all works, like the video, subscribe for more deep dives, and share it with "
            "someone who's curious about AI. Thanks for watching.",
            [quote.animate.shift(UP * 0.7), LaggedStart(*[FadeIn(c, scale=0.6) for c in cta], lag_ratio=0.25)],
            [LaggedStart(*[Indicate(c, scale_factor=1.12) for c in cta], lag_ratio=0.3)],
        )
        self.beat(1.5)
        self.wipe(1.2)
