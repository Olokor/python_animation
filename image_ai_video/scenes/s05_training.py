from scenes.common import *


class S05Training(BaseScene):
    """How vision-language models learn: image-text pairs and contrastive training."""

    def construct(self):
        card = title_card(4, "Learning From Pictures and Words", "How models connect images to language", MINT)
        self.narrate(
            "Here's a question most explanations skip. How does a model learn that this cluster of patches means "
            "dog, and that the word dog belongs with it? Nobody writes those rules by hand.",
            [FadeIn(card, shift=UP * 0.3)],
            [],
        )
        tag = section_tag(4, "Training on image and text pairs", MINT)
        self.play(FadeOut(card), FadeIn(tag), run_time=0.7)

        pairs = [("dog.jpg", "a dog on a chair"), ("landscape.jpg", "mountains, a lake, and a red car"),
                 ("kitchen.jpg", "a man holding a cup in a kitchen"), ("boy_ball.jpg", "a boy holding a red ball")]
        cards = Group()
        for f, cap in pairs:
            p = photo(f, 2.1, MINT)
            c = T(cap, 20, INK)
            if c.width > 2.75:
                c.scale_to_fit_width(2.75)
            cards.add(Group(p, c.next_to(p, DOWN, buff=0.15)))
        cards.arrange(RIGHT, buff=0.45).shift(UP * 0.3)
        more = T("× hundreds of millions", 34, MINT, BOLD).next_to(cards, DOWN, buff=0.6)
        self.narrate(
            "Instead, models learn from enormous collections of images paired with text. A photo and its caption. "
            "A product shot and its description. OpenAI's CLIP model, for example, was trained on roughly four "
            "hundred million image and text pairs gathered from the internet.",
            [LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cards], lag_ratio=0.25)],
            [],
            [Write(more)],
        )
        self.wipe(keep=[tag])

        # two encoders feeding one shared space
        img_enc = stage("Image encoder", CYAN, 2.8, 0.8, 22).move_to(LEFT * 4.6 + UP * 1.3)
        txt_enc = stage("Text encoder", VIOLET, 2.8, 0.8, 22).move_to(LEFT * 4.6 + DOWN * 1.3)
        space = Circle(2.4, stroke_color=BLUE, stroke_width=2, fill_color=PANEL, fill_opacity=0.6).shift(RIGHT * 2.2)
        space_t = T("shared embedding space", 20, MUTED).next_to(space, UP, buff=0.15)
        cols = [MINT, AMBER, PINK, CYAN]
        rng = np.random.default_rng(4)
        start_i = [space.get_center() + np.array([*rng.uniform(-1.7, 1.7, 2), 0]) for _ in range(4)]
        start_t = [space.get_center() + np.array([*rng.uniform(-1.7, 1.7, 2), 0]) for _ in range(4)]
        targets = [space.get_center() + 1.35 * np.array([np.cos(a), np.sin(a), 0]) for a in (0.5, 2.1, 3.7, 5.3)]
        idots = VGroup(*[Square(0.22, color=c, fill_color=c, fill_opacity=0.9).move_to(p) for c, p in zip(cols, start_i)])
        tdots = VGroup(*[Dot(p, radius=0.12, color=c) for c, p in zip(cols, start_t)])
        a1 = arrow(img_enc.get_right(), space.get_left() + UP * 0.6, CYAN)
        a2 = arrow(txt_enc.get_right(), space.get_left() + DOWN * 0.6, VIOLET)
        legend = VGroup(VGroup(Square(0.2, color=INK, fill_opacity=0.9), T("image", 18, MUTED)).arrange(RIGHT, buff=0.12),
                        VGroup(Dot(radius=0.1, color=INK), T("caption", 18, MUTED)).arrange(RIGHT, buff=0.12)
                        ).arrange(RIGHT, buff=0.5).next_to(space, DOWN, buff=0.25)
        self.narrate(
            "One popular approach is called contrastive learning. Two encoders run side by side. One turns images "
            "into vectors, the other turns text into vectors, and both land in the same mathematical space.",
            [FadeIn(img_enc), FadeIn(txt_enc)],
            [DrawBorderThenFill(space), FadeIn(space_t)],
            [GrowArrow(a1), GrowArrow(a2), FadeIn(idots), FadeIn(tdots), FadeIn(legend)],
        )
        self.narrate(
            "During training, the model is rewarded when a photo lands close to its own caption, and pushed away "
            "from every other caption. Repeat that hundreds of millions of times, and images and words that mean "
            "the same thing end up as neighbors.",
            W(2, [idots[i].animate.move_to(targets[i] + LEFT * 0.2) for i in range(4)]
              + [tdots[i].animate.move_to(targets[i] + RIGHT * 0.2) for i in range(4)]),
            [LaggedStart(*[Circumscribe(VGroup(idots[i], tdots[i]), Circle, color=cols[i], fade_out=True)
                           for i in range(4)], lag_ratio=0.2)],
        )
        self.wipe(keep=[tag])

        # similarity matrix
        n = 4
        thumbs = Group(*[photo(f, 0.85, MUTED) for f, _ in pairs]).arrange(DOWN, buff=0.12)
        caps = VGroup(*[T(c.split(",")[0][:16], 18, MUTED) for _, c in pairs])
        cell = 0.98
        rng = np.random.default_rng(1)
        sim = rng.uniform(0.05, 0.3, (n, n))
        np.fill_diagonal(sim, [0.92, 0.88, 0.9, 0.86])
        grid = VGroup(*[Square(cell, stroke_color=BLUE, stroke_width=1,
                               fill_color=interpolate_color(ManimColor(PANEL), ManimColor(MINT), sim[i, j]),
                               fill_opacity=1) for i in range(n) for j in range(n)])
        grid.arrange_in_grid(n, n, buff=0.03).shift(LEFT * 1.6 + DOWN * 0.2)
        thumbs.next_to(grid, LEFT, buff=0.25)
        for t, row in zip(thumbs, range(n)):
            t.match_y(grid[row * n])
        for j, c in enumerate(caps):
            c.rotate(PI / 5).next_to(grid[j], UP, buff=0.2)
        diag = VGroup(*[grid[i * n + i] for i in range(n)])
        eq = formula(r"\text{sim}(a,b)=\frac{a\cdot b}{\lVert a\rVert\,\lVert b\rVert}", INK, 40).shift(RIGHT * 3.9 + UP * 0.6)
        eq_t = T("cosine similarity", 22, MUTED).next_to(eq, DOWN, buff=0.3)
        self.narrate(
            "You can picture it as a grid. Images down the side, captions across the top. Training pushes the "
            "diagonal, the true matches, to light up, and everything else to go dark. The score is usually cosine "
            "similarity, basically how closely two vectors point in the same direction.",
            [FadeIn(thumbs), FadeIn(caps)],
            [LaggedStart(*[FadeIn(g, scale=0.7) for g in grid], lag_ratio=0.04)],
            [LaggedStart(*[Indicate(d, color=MINT, scale_factor=1.15) for d in diag], lag_ratio=0.2)],
            [Write(eq), FadeIn(eq_t)],
        )
        self.wipe(keep=[tag])

        steps = VGroup(
            chip("1  Learn to match images and text", CYAN, 26),
            chip("2  Connect vision to a language model", VIOLET, 26),
            chip("3  Fine tune on questions, answers, instructions", PINK, 26),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        warn = T("Exact training recipes for ChatGPT's models are not public.", 22, AMBER).to_edge(DOWN, buff=0.7)
        self.narrate(
            "Assistants like ChatGPT go further than matching. Broadly, a visual encoder is connected to a large "
            "language model, then the whole system is trained on images paired with questions, answers, and "
            "instructions, so it learns to talk about what it sees. The exact recipes for ChatGPT's models "
            "aren't public, so treat this as the general shape, not a blueprint.",
            [FadeIn(steps[0], shift=RIGHT * 0.3)],
            [FadeIn(steps[1], shift=RIGHT * 0.3)],
            [FadeIn(steps[2], shift=RIGHT * 0.3)],
            [FadeIn(warn, shift=UP * 0.2)],
        )
        self.wipe(1.0)
