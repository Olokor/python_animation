from scenes.common import *


class S06Pipeline(BaseScene):
    """How a ChatGPT-style multimodal model processes an image."""

    def construct(self):
        card = title_card(5, "How ChatGPT Processes an Image", "From upload to answer", CYAN)
        self.narrate(
            "Now we can put the pieces together. What actually happens between the moment you upload a photo "
            "and the moment ChatGPT starts typing?",
            [FadeIn(card, shift=UP * 0.3)],
            [],
        )
        tag = section_tag(5, "The multimodal pipeline", CYAN)
        self.play(FadeOut(card), FadeIn(tag), run_time=0.7)

        names = ["Image input", "Preprocessing", "Visual encoder", "Visual tokens",
                 "Multimodal model", "Language generation", "Response"]
        cols = [CYAN, BLUE, VIOLET, PINK, MINT, AMBER, CYAN]
        col = VGroup(*[stage(n, c, 3.0, 0.62, 19) for n, c in zip(names, cols)]).arrange(DOWN, buff=0.26)
        col.to_edge(LEFT, buff=0.6).shift(DOWN * 0.25)
        arrs = VGroup(*[Arrow(col[i].get_bottom(), col[i + 1].get_top(), buff=0.03, color=MUTED,
                              stroke_width=2.5, max_tip_length_to_length_ratio=0.4) for i in range(6)])
        for b in col:
            b.set_opacity(0.3)
        self.narrate(
            "Here's the full journey in seven steps. One honest disclaimer first: different ChatGPT models don't "
            "all share one identical architecture, and the exact internals aren't public. What follows is the "
            "well-established general pattern behind modern multimodal models.",
            [LaggedStart(*[FadeIn(b, shift=RIGHT * 0.2) for b in col], lag_ratio=0.12), FadeIn(arrs)],
            W(2, []),
        )

        def focus(i):
            anims = [col[i].animate.set_opacity(1).scale(1.06)]
            if i > 0:
                anims.append(col[i - 1].animate.set_opacity(0.55).scale(1 / 1.06))
            return anims

        area = RIGHT * 2.6 + DOWN * 0.2
        ph = photo("person_red_shirt.jpg", 3.9).move_to(area)
        self.narrate(
            "Step one, image input. You upload a photo. Right now it's just a file full of pixel values.",
            focus(0),
            [FadeIn(ph, shift=LEFT * 0.4)],
        )

        sq = photo("person_red_shirt.jpg", 3.6).move_to(area + LEFT * 2.0)
        norm = formula(r"x' = \frac{x-\mu}{\sigma}", INK, 40).move_to(area + RIGHT * 2.4 + UP * 1.0)
        norm_t = T("normalize values", 20, MUTED).next_to(norm, DOWN, buff=0.2)
        res = T("resize  •  crop  •  split into patches", 22, BLUE).move_to(area + DOWN * 2.6)
        grid = VGroup()
        img = sq.img
        for c in range(1, 6):
            x = img.get_left()[0] + img.width * c / 6
            grid.add(Line([x, img.get_top()[1], 0], [x, img.get_bottom()[1], 0], color=BLUE, stroke_width=1.5))
        for r in range(1, 5):
            y = img.get_top()[1] - img.height * r / 5
            grid.add(Line([img.get_left()[0], y, 0], [img.get_right()[0], y, 0], color=BLUE, stroke_width=1.5))
        self.narrate(
            "Step two, preprocessing. The image may be resized, cropped into tiles, normalized so the numbers "
            "sit in a range the model expects, and divided into patches. The details depend on the model.",
            focus(1),
            [ReplacementTransform(ph, sq)],
            [Write(norm), FadeIn(norm_t)],
            [Create(grid, lag_ratio=0.1), FadeIn(res, shift=UP * 0.2)],
        )

        enc = stage("Visual encoder", VIOLET, 2.6, 1.2, 24).move_to(area + RIGHT * 2.3)
        a = arrow(sq.get_right(), enc.get_left(), VIOLET)
        vecs = VGroup(*[vector_bar(np.random.default_rng(i).normal(0.3, 0.4, 7), [CYAN, BLUE, VIOLET][i % 3], 0.1, 0.6)
                        for i in range(3)]).arrange(RIGHT, buff=0.25).next_to(enc, DOWN, buff=0.5)
        self.narrate(
            "Step three, the visual encoder. Often a vision transformer, it turns those patches into learned "
            "numerical representations. Vectors that capture edges, colors, textures, objects, and how they relate.",
            focus(2),
            [FadeOut(norm), FadeOut(norm_t), FadeOut(res), FadeIn(enc), GrowArrow(a)],
            [pulses([a], VIOLET), LaggedStart(*[GrowFromEdge(v, DOWN) for v in vecs], lag_ratio=0.15)],
        )

        toks = patch_grid("person_red_shirt.jpg", 6, 5, 0.36, 0.06)
        strip = VGroup(*[t.copy().scale(1.4) for t in toks]).arrange_in_grid(3, 10, buff=0.08)
        strip.move_to(area + UP * 0.5)
        strip_t = T("a sequence of visual tokens", 22, PINK).next_to(strip, DOWN, buff=0.35)
        self.narrate(
            "Step four. The result is a collection of visual tokens, a sequence of feature vectors representing the "
            "image. Notice what this is not. It's not a caption. The model doesn't have to squash your photo into one "
            "sentence first. It keeps a rich, detailed representation.",
            focus(3),
            [FadeOut(VGroup(grid, enc, a, vecs)), FadeOut(sq), FadeIn(strip, lag_ratio=0.05)],
            [FadeIn(strip_t)],
            [Indicate(strip, color=PINK, scale_factor=1.03)],
        )

        q_words = ["What", "color", "is", "the", "person's", "shirt?"]
        qt = VGroup(*[chip(w_, AMBER, 18, 0.2, 0.12) for w_ in q_words]).arrange(RIGHT, buff=0.08)
        qt.next_to(strip, UP, buff=0.55)
        mm = stage("Multimodal model", MINT, 6.5, 1.0, 26).move_to(area + DOWN * 2.0)
        lines_ = VGroup(*[Line(t.get_bottom(), mm.get_top() + RIGHT * ((i % 10 - 4.5) * 0.5), stroke_width=1,
                               color=PINK, stroke_opacity=0.5) for i, t in enumerate(strip)])
        lines_q = VGroup(*[Line(t.get_bottom(), mm.get_top() + RIGHT * ((i - 2.5) * 0.4), stroke_width=1.6,
                                color=AMBER, stroke_opacity=0.7) for i, t in enumerate(qt)])
        self.narrate(
            "Step five is where image and language meet. Your question, what color is the person's shirt, becomes "
            "text tokens. Visual tokens and text tokens flow into the same multimodal model, which processes them "
            "together. The word shirt can now connect directly to the patches that contain the shirt.",
            focus(4),
            [FadeOut(strip_t), LaggedStart(*[FadeIn(t, shift=DOWN * 0.2) for t in qt], lag_ratio=0.1)],
            [FadeIn(mm), Create(lines_, lag_ratio=0.02), Create(lines_q)],
            [Indicate(qt[5], color=AMBER), Indicate(VGroup(strip[14], strip[15], strip[20], strip[21]), color=CORAL)],
        )

        answer = ["The", "person", "is", "wearing", "a", "red", "shirt."]
        ans = Text(" ".join(answer), font=FONT, font_size=32, color=INK, t2c={"red": CORAL})
        ans.move_to(area + DOWN * 3.2)
        if ans.width > 8.5:
            ans.scale_to_fit_width(8.5)
        self.narrate(
            "Step six, language generation. The model writes its answer one token at a time. Each new word is "
            "predicted from the image, your question, and every word it has already written.",
            focus(5),
            W(3, [LaggedStart(*[FadeIn(w_, shift=UP * 0.15) for w_ in ans], lag_ratio=0.45)]),
        )
        self.narrate(
            "Step seven, the response. The person is wearing a red shirt.",
            focus(6),
            [Circumscribe(ans, color=MINT)],
        )
        self.wipe(keep=[tag])

        facts = VGroup(
            chip("Visual encoders", CYAN, 24), chip("Image patches or crops", BLUE, 24),
            chip("Learned visual representations", VIOLET, 24), chip("Language model processing", MINT, 24),
        ).arrange_in_grid(2, 2, buff=0.35)
        plus = T("combined in different ways by different models", 24, MUTED).next_to(facts, DOWN, buff=0.5)
        no = chip("No forced 'convert to one caption' step", AMBER, 22).next_to(plus, DOWN, buff=0.45)
        self.narrate(
            "So the takeaway: modern multimodal models combine visual encoders, image patches or crops, learned "
            "visual representations, and language model processing. Different models mix these differently. "
            "And none of this requires turning your image into a single caption before the model reasons about it.",
            [LaggedStart(*[FadeIn(f, scale=0.8) for f in facts], lag_ratio=0.2)],
            [FadeIn(plus)],
            [FadeIn(no, shift=UP * 0.2)],
        )
        self.wipe(1.0)
