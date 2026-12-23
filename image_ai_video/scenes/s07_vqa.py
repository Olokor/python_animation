from scenes.common import *


def dominant_colors(name, k=5):
    im = Image.open(ASSETS / name).convert("RGB").resize((240, 180))
    q = im.quantize(colors=k, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()[:k * 3]
    counts = sorted(q.getcolors(), reverse=True)
    total = sum(c for c, _ in counts)
    return [((pal[i * 3] / 255, pal[i * 3 + 1] / 255, pal[i * 3 + 2] / 255), c / total) for c, i in counts]


class S07VisualQA(BaseScene):
    """Visual question answering on a kitchen photo."""

    def construct(self):
        card = title_card(6, "Answering Questions About Images", "Detection, relationships, and context", BLUE)
        self.narrate(
            "Describing a photo is one thing. Answering specific questions about it is harder. Let's ask a model "
            "five questions about one kitchen.",
            [FadeIn(card, shift=UP * 0.3)],
            [],
        )
        tag = section_tag(6, "Visual question answering", BLUE)
        self.play(FadeOut(card), FadeIn(tag), run_time=0.7)

        ph = photo("kitchen.jpg", 4.9, BLUE).to_edge(LEFT, buff=0.55).shift(DOWN * 0.25)
        qs = ["What objects are visible?", "How many cups are on the table?", "What is the person doing?",
              "What is the dominant color?", "Is it indoors or outdoors?"]
        qlist = VGroup(*[T(f"{i + 1}. {q}", 22, MUTED) for i, q in enumerate(qs)]).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        qlist.to_edge(RIGHT, buff=0.55).to_edge(UP, buff=1.1)
        self.play(FadeIn(ph, shift=RIGHT * 0.3), FadeIn(qlist, lag_ratio=0.15), run_time=1.2)
        m = META["kitchen"]
        ans_pos = qlist.get_bottom() + DOWN * 1.2

        def ask(i):
            return [qlist[i].animate.set_color(INK).scale(1.05)] + ([qlist[i - 1].animate.set_color(MUTED).scale(1 / 1.05)] if i else [])

        # Q1 detection
        b_cups = VGroup(*[ibox(ph, b, CYAN, "CUP", 14, stroke=2.5) for b in m["cups_table"]])
        b_table = ibox(ph, m["table"], AMBER, "TABLE", 14, below=True, fill=0.03)
        b_person = ibox(ph, m["person"], PINK, "PERSON", 14, fill=0.03)
        b_window = ibox(ph, m["window"], MINT, "WINDOW", 14)
        a1 = chip("cups, table, person, window, plate...", BLUE, 20).move_to(ans_pos)
        self.narrate(
            "Question one: what objects are visible? This is object detection. The model locates things and "
            "classifies them. Cups. A table. A person. A window.",
            ask(0),
            [LaggedStart(*[Create(b) for b in b_cups], lag_ratio=0.2)],
            [Create(b_table)],
            [Create(b_person), Create(b_window)],
            [FadeIn(a1, shift=UP * 0.2)],
        )

        # Q2 counting with reasoning
        nums = VGroup(*[Circle(0.2, color=CYAN, fill_color=CYAN, fill_opacity=0.9).move_to(b[0].get_top() + UP * 0.05)
                        for b in b_cups])
        nlabels = VGroup(*[T(str(i + 1), 18, BG, BOLD).move_to(n) for i, n in enumerate(nums)])
        held = ibox(ph, m["cup_held"], CORAL, "IN HAND", 13, stroke=2.5)
        a2 = chip("3 cups on the table (a 4th is in his hand)", BLUE, 20).move_to(ans_pos)
        self.narrate(
            "Question two: how many cups are on the table? Now it has to count, and read the question carefully. "
            "Three on the table. There's a fourth cup, but it's in his hand, not on the table.",
            ask(1),
            [FadeOut(a1), FadeOut(VGroup(b_table, b_person, b_window)), LaggedStart(*[FadeIn(n, scale=0.4) for n in nums]),
             FadeIn(nlabels)],
            [Create(held)],
            [FadeIn(a2, shift=UP * 0.2)],
        )

        # Q3 relationships
        rel = VGroup(chip("PERSON", PINK, 22), T("→", 30, MUTED), chip("HOLDING", AMBER, 22),
                     T("→", 30, MUTED), chip("CUP", CYAN, 22)).arrange(RIGHT, buff=0.18).move_to(ans_pos)
        face = ibox(ph, m["face"], PINK, stroke=2.5)
        link = DashedLine(face.get_bottom(), held[0].get_left(), color=AMBER)
        self.narrate(
            "Question three: what is the person doing? Detecting objects isn't enough here. The model has to "
            "understand a relationship between them. Person, holding, cup. Probably about to take a drink.",
            ask(2),
            [FadeOut(a2), FadeOut(VGroup(nums, nlabels, b_cups)), Create(face)],
            [Create(link)],
            [FadeIn(rel, lag_ratio=0.3)],
        )

        # Q4 dominant color from real pixel statistics
        dc = dominant_colors("kitchen.jpg")
        bar = VGroup(*[Rectangle(width=max(0.08, 5.2 * p), height=0.55, stroke_width=0,
                                 fill_color=rgb_to_color(c), fill_opacity=1) for c, p in dc]).arrange(RIGHT, buff=0)
        bar.move_to(ans_pos)
        bar_t = T("measured from this image's pixels", 18, MUTED).next_to(bar, DOWN, buff=0.15)
        a4 = chip("warm beige and cream", BLUE, 20).next_to(bar, UP, buff=0.2)
        self.narrate(
            "Question four: what's the dominant color? Here we can literally measure it from the pixels. "
            "Mostly warm beige and cream from the walls and floor.",
            ask(3),
            [FadeOut(rel), FadeOut(face), FadeOut(link), FadeOut(held)],
            [GrowFromEdge(bar, LEFT), FadeIn(bar_t)],
            [FadeIn(a4)],
        )

        # Q5 context
        cues = VGroup(ibox(ph, m["window"], MINT, "WINDOW", 13), ibox(ph, [0.74, 0.07, 1.0, 0.34], MINT, "CABINETS", 13),
                      ibox(ph, [0.0, 0.46, 1.0, 0.5], MINT, "COUNTER", 13))
        a5 = chip("Indoors: a kitchen", BLUE, 22).move_to(ans_pos)
        self.narrate(
            "Question five: indoors or outdoors? There's sky in the window, so a naive guess might say outdoors. "
            "But the cabinets, the counter, and the window frame all point to the same context: an indoor kitchen.",
            ask(4),
            [FadeOut(VGroup(bar, bar_t, a4)), Create(cues[0])],
            [Create(cues[1]), Create(cues[2])],
            [FadeIn(a5, shift=UP * 0.2)],
        )
        self.wipe(keep=[tag])

        skills = VGroup(chip("Detection", CYAN, 26), chip("Classification", BLUE, 26),
                        chip("Relationships", AMBER, 26), chip("Context", MINT, 26)).arrange(RIGHT, buff=0.35)
        skills.shift(UP * 1.6)
        ph2 = photo("kitchen.jpg", 3.0, CORAL).shift(DOWN * 1.3 + LEFT * 2.6)
        wrong = bubble("There are 4 cups on the table.", CORAL, 5.0, 24).shift(DOWN * 1.0 + RIGHT * 2.8)
        x = Cross(wrong, stroke_color=CORAL, stroke_width=5)
        lim = T("miscounts  •  missed small details  •  confident inventions", 22, CORAL).to_edge(DOWN, buff=0.45)
        self.narrate(
            "Real visual understanding stacks all four skills: detection, classification, relationships, and context. "
            "And it doesn't always work. A model might confidently say there are four cups on the table. It can miscount, "
            "miss small details, or describe something that isn't there at all.",
            [LaggedStart(*[FadeIn(s_, shift=UP * 0.2) for s_ in skills], lag_ratio=0.2)],
            [FadeIn(ph2), FadeIn(wrong, shift=LEFT * 0.2)],
            [Create(x)],
            [FadeIn(lim, shift=UP * 0.2)],
        )
        self.wipe(1.0)
