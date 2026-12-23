from scenes.common import *


class S01Hook(BaseScene):
    """0:00 to ~1:20. The question that drives the whole video."""

    def construct(self):
        ph = photo("person.jpg", 4.3).shift(LEFT * 3.3 + DOWN * 0.1)
        win = chat_window(6.0, 5.0, "AI Assistant").shift(RIGHT * 3.3 + DOWN * 0.1)
        q = bubble("What is this person doing?", BLUE, 3.8, 24).move_to(win).shift(UP * 1.25 + RIGHT * 0.7)

        self.narrate(
            "Take a photo of someone standing in a park. Upload it, and ask one simple question. "
            "What is this person doing?",
            [FadeIn(ph, shift=UP * 0.4, scale=0.95)],
            [FadeIn(win, shift=LEFT * 0.4)],
            [FadeIn(q, shift=UP * 0.2)],
        )

        thumb = photo("person.jpg", 1.0, BLUE).move_to(win).shift(LEFT * 1.9 + UP * 0.35)
        dots = VGroup(*[Dot(radius=0.07, color=CYAN) for _ in range(3)]).arrange(RIGHT, buff=0.15)
        dots.move_to(win).shift(RIGHT * 0.6 + DOWN * 1.0)
        self.narrate(
            "About a second later, an answer comes back.",
            [TransformFromCopy(ph, thumb)],
            [FadeIn(dots, lag_ratio=0.3)],
        )

        ans = bubble("This person is standing outdoors, wearing a blue shirt, and holding a smartphone.",
                     VIOLET, 4.9, 21).move_to(win).shift(DOWN * 1.45 + RIGHT * 0.15)
        m = META["person"]
        b_person = ibox(ph, m["person"], CYAN, "OUTDOORS", 16, fill=0.03, below=True)
        b_shirt = ibox(ph, m["torso"], BLUE, "BLUE SHIRT", 16)
        hx, hy = m["hand"]
        b_phone = ibox(ph, [hx - 0.045, hy - 0.08, hx + 0.035, hy + 0.03], PINK, "PHONE", 16)
        self.narrate(
            "This person is standing outdoors, wearing a blue shirt, and holding a smartphone. "
            "And here's what's wild. Every single detail in that sentence is correct.",
            [FadeOut(dots), FadeIn(ans, shift=UP * 0.2)],
            [Create(b_person)],
            [Create(b_shirt)],
            [Create(b_phone)],
            [],
        )
        self.wipe()

        boxes, arrows = flow_chain(["USER", "IMAGE", "AI", "RESPONSE"], [CYAN, BLUE, VIOLET, PINK],
                                   width=2.3, height=0.95, buff=0.8, size=26)
        self.narrate(
            "On the surface, the flow looks simple. A user sends an image, an AI model processes it, "
            "and a response comes back in plain language.",
            [LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in boxes], lag_ratio=0.3)],
            [LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.3)],
            [pulses(arrows, CYAN)],
        )
        flow = VGroup(boxes, arrows)
        self.play(flow.animate.scale(0.7).to_edge(UP, buff=0.5), run_time=0.8)

        # quick montage of what this technology can do
        h = 2.05
        p1 = photo("dog.jpg", h)
        p2 = photo("landscape.jpg", h)
        p3 = photo("person_background.jpg", h)
        p4 = photo("person_red_shirt.jpg", h)
        p5 = photo("person_empty_hand.jpg", h)
        row1 = Group(p1, p2, p3).arrange(RIGHT, buff=0.35)
        row2 = Group(p4, p5).arrange(RIGHT, buff=0.35)
        grid = Group(row1, row2).arrange(DOWN, buff=0.45).shift(DOWN * 0.55)
        cap = chip("a dog sitting on a wooden chair", MINT, 15, 0.85).next_to(p1, DOWN, buff=-0.45)
        cap[1].set_color(BG)
        lm = META["landscape"]
        det = VGroup(*[ibox(p2, lm[k], c, k.upper(), 11, stroke=2) for k, c in
                       [("house", CYAN), ("car", PINK), ("tree", MINT), ("lake", BLUE)]])
        a3 = photo("person_transparent.jpg", h).move_to(p3)
        a4 = photo("person_suit.jpg", h).move_to(p4)
        a5 = photo("person_hand_phone.jpg", h).move_to(p5)
        labels = VGroup(*[T(t, 18, MUTED).next_to(p, DOWN, buff=0.1) for t, p in
                          [("describe", p1), ("detect", p2), ("remove background", p3),
                           ("change clothes", p4), ("add an object", p5)]])

        self.narrate(
            "And it goes way beyond describing pictures. The same family of technology can describe a scene, "
            "find every object in it, cut a person out of their background, swap a red T-shirt for a black suit, "
            "or put a phone into an empty hand.",
            [FadeIn(grid, lag_ratio=0.15), FadeIn(labels)],
            [FadeIn(cap, shift=UP * 0.1)],
            [LaggedStart(*[Create(d) for d in det], lag_ratio=0.2)],
            [FadeIn(a3)],
            [FadeIn(a4)],
            [FadeIn(a5)],
        )
        self.wipe()

        l1 = T("How can a computer look at a photograph,", 38)
        l2 = T("understand what is happening inside it,", 38)
        l3 = T("and explain it in human language?", 38, CYAN)
        l4 = T("And how can the same technology transform it?", 38, VIOLET)
        qblock = VGroup(l1, l2, l3, l4).arrange(DOWN, buff=0.35)
        self.narrate(
            "So here's the real question. How can a computer look at a photograph, understand what is happening "
            "inside it, and explain what it sees using human language? And how can the same technology "
            "completely transform that photograph?",
            [FadeIn(l1, shift=UP * 0.2)], [FadeIn(l2, shift=UP * 0.2)],
            [FadeIn(l3, shift=UP * 0.2)], W(1.4, [FadeIn(l4, shift=UP * 0.2)]),
        )
        self.beat(0.8)

        t = T("Behind the scenes", 64, INK, BOLD)
        sub = T("How ChatGPT Understands and Edits Images", 30, MUTED)
        g = VGroup(t, sub).arrange(DOWN, buff=0.35)
        line = Line(LEFT * 2, RIGHT * 2, color=CYAN, stroke_width=4).next_to(g, DOWN, buff=0.4)
        self.narrate(
            "Over the next twenty five minutes we'll take it apart piece by piece, from raw pixels to "
            "generated images. Let's go behind the scenes.",
            [FadeOut(qblock, shift=UP * 0.4)],
            [Write(t), FadeIn(sub, shift=UP * 0.2)],
            [Create(line)],
        )
        self.wipe(1.0)
