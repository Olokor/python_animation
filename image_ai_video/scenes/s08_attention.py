from scenes.common import *


def heatmap(ph, center, sigma=0.08, color=AMBER, opacity=0.75):
    """Soft blob overlay at normalized center, sized to the photo."""
    h, w = 180, 240
    yy, xx = np.mgrid[0:h, 0:w]
    cx, cy = center[0] * w, center[1] * h
    g = np.exp(-(((xx - cx) / (sigma * w)) ** 2 + ((yy - cy) / (sigma * w)) ** 2) / 2)
    rgba = np.zeros((h, w, 4), np.uint8)
    rgba[..., :3] = (np.array(ManimColor(color).to_rgb()) * 255).astype(np.uint8)
    rgba[..., 3] = (g * 255 * opacity).astype(np.uint8)
    over = ImageMobject(rgba)
    over.height = ph.img.height
    over.move_to(ph.img)
    return over


class S08Attention(BaseScene):
    """Attention: how words and image regions find each other."""

    def construct(self):
        card = title_card(7, "Attention", "How words find the right pixels", AMBER)
        self.narrate(
            "We keep saying the word shirt connects to the shirt patches. The mechanism that makes those connections "
            "possible is called attention, and it's the beating heart of transformers.",
            [FadeIn(card, shift=UP * 0.3)],
            [],
        )
        tag = section_tag(7, "Attention", AMBER)
        self.play(FadeOut(card), FadeIn(tag), run_time=0.7)

        words = ["The", "boy", "is", "holding", "a", "red", "ball."]
        wchips = VGroup(*[chip(w_, MUTED, 26, 0.1) for w_ in words]).arrange(RIGHT, buff=0.15).to_edge(UP, buff=1.0)
        ph = photo("boy_ball.jpg", 4.5, AMBER).shift(DOWN * 1.1)
        m = META["boy_ball"]
        r_boy = ibox(ph, m["boy"], CYAN, stroke=2.5, fill=0.04)
        r_arm = ibox(ph, m["arm"], VIOLET, stroke=2.5)
        r_ball = ibox(ph, m["ball"], CORAL, stroke=3)

        def link(i, rect, color):
            return [wchips[i][0].animate.set_stroke(color).set_fill(color, 0.3),
                    Create(CurvedArrow(wchips[i].get_bottom(), rect.get_top(), color=color, angle=-0.4,
                                       stroke_width=3, tip_length=0.18))]

        self.narrate(
            "Take a sentence: the boy is holding a red ball. And a matching photo. To understand both together, "
            "the model has to figure out which words go with which regions.",
            [LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in wchips], lag_ratio=0.1)],
            [FadeIn(ph, shift=UP * 0.3)],
        )
        self.narrate(
            "Boy points to the child. Holding points to the arm and hand. Red and ball both point to that round red "
            "object. That matching, this goes with that, is exactly what attention computes.",
            link(1, r_boy, CYAN) + [Create(r_boy)],
            link(3, r_arm, VIOLET) + [Create(r_arm)],
            link(5, r_ball, CORAL) + link(6, r_ball, CORAL) + [Create(r_ball)],
            [],
        )
        self.wipe(keep=[tag])

        eq = formula(r"\mathrm{Attention}(Q,K,V)=\mathrm{softmax}\!\left(\frac{QK^{\top}}{\sqrt{d_k}}\right)V", INK, 50)
        eq.shift(UP * 1.6)
        qkv = VGroup(
            VGroup(chip("Q  Query", CYAN, 24), T("what am I looking for?", 22, MUTED)).arrange(DOWN, buff=0.15),
            VGroup(chip("K  Key", VIOLET, 24), T("what do I contain?", 22, MUTED)).arrange(DOWN, buff=0.15),
            VGroup(chip("V  Value", AMBER, 24), T("what do I pass along?", 22, MUTED)).arrange(DOWN, buff=0.15),
        ).arrange(RIGHT, buff=0.9).shift(DOWN * 0.6)
        self.narrate(
            "Here's the formula. Don't panic, it's three simple ideas. Every token produces a query, what am I "
            "looking for. A key, what do I contain. And a value, the information I'll hand over if you pick me.",
            [Write(eq)],
            [FadeIn(qkv[0], shift=UP * 0.2)],
            [FadeIn(qkv[1], shift=UP * 0.2)],
            [FadeIn(qkv[2], shift=UP * 0.2)],
        )
        self.narrate(
            "Compare the query against every key with a dot product, divide by the square root of the vector size "
            "to keep the numbers stable, and softmax turns the scores into weights that add up to one. Then mix the "
            "values using those weights.",
            [Indicate(eq, color=CYAN, scale_factor=1.05)],
            [Circumscribe(eq, color=AMBER)],
            [],
        )
        self.wipe(keep=[tag])

        # the word "ball" querying real image patches
        ball_chip = chip("ball", CORAL, 30).to_edge(LEFT, buff=0.8).shift(UP * 1.6)
        q_t = T("query", 20, CORAL).next_to(ball_chip, DOWN, buff=0.15)
        bb = m["ball"]
        bc = ((bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2)
        crops = [(bc[0], bc[1]), (0.44, 0.45), (0.15, 0.25), (0.8, 0.85), (0.5, 0.15), (0.3, 0.75)]
        weights = np.array([4.0, 1.2, 0.2, 0.1, 0.3, 0.2])
        weights = np.exp(weights) / np.exp(weights).sum()
        arr = image_array("boy_ball.jpg")
        H_, W_, _ = arr.shape
        patches = Group()
        for (u, v) in crops:
            x0, y0 = int(u * W_) - 60, int(v * H_) - 60
            x0, y0 = max(0, min(W_ - 120, x0)), max(0, min(H_ - 120, y0))
            t = ImageMobject(np.ascontiguousarray(arr[y0:y0 + 120, x0:x0 + 120]))
            t.height = 1.05
            patches.add(Group(t, SurroundingRectangle(t, buff=0, color=MUTED, stroke_width=2)))
        patches.arrange(RIGHT, buff=0.35).shift(RIGHT * 0.9 + UP * 1.4)
        lines_ = VGroup(*[Line(ball_chip.get_right(), p.get_left() + UP * 0.0, color=CORAL,
                               stroke_width=1 + 9 * w_, stroke_opacity=0.25 + 0.75 * w_ / weights.max())
                          for p, w_ in zip(patches, weights)])
        bars = VGroup(*[Rectangle(width=0.7, height=max(0.05, 2.6 * w_), stroke_width=0,
                                  fill_color=CORAL, fill_opacity=0.85) for w_ in weights])
        base_y = patches.get_bottom()[1] - 3.0
        for b, p in zip(bars, patches):
            b.move_to([p.get_x(), base_y + b.height / 2, 0])
        bars_lab = VGroup(*[T(f"{w_:.2f}", 18, INK).next_to(b, DOWN, buff=0.1) for b, w_ in zip(bars, weights)])
        sm = T("softmax weights", 20, MUTED).next_to(bars_lab, DOWN, buff=0.2)
        self.narrate(
            "Watch it in action. The word ball sends out its query. Every image patch answers with its key. "
            "The patch containing the red ball matches strongly, so it gets most of the weight. Sky and grass get "
            "almost nothing.",
            [FadeIn(ball_chip), FadeIn(q_t)],
            [LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in patches], lag_ratio=0.12)],
            [Create(lines_, lag_ratio=0.1)],
            [LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.1), FadeIn(bars_lab), FadeIn(sm)],
            [patches[0][1].animate.set_stroke(CORAL, 5)],
        )
        self.wipe(keep=[tag])

        ph2 = photo("boy_ball.jpg", 4.6, AMBER).shift(LEFT * 3.4 + DOWN * 0.2)
        hm = heatmap(ph2, bc, 0.06, CORAL, 0.8)
        hm2 = heatmap(ph2, ((m["boy"][0] + m["boy"][2]) / 2, 0.45), 0.13, CYAN, 0.5)
        lab = VGroup(chip("ball", CORAL, 24), chip("boy", CYAN, 24)).arrange(DOWN, buff=0.3).next_to(ph2, RIGHT, buff=0.6)
        disc = VGroup(T("Educational illustration.", 24, AMBER, BOLD),
                      T("Not a readout of ChatGPT's real attention maps.", 22, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        disc.next_to(lab, DOWN, buff=0.6).align_to(lab, LEFT)
        if disc.get_right()[0] > 6.6:
            disc.scale_to_fit_width(6.6 - disc.get_left()[0]).align_to(lab, LEFT)
        self.narrate(
            "Paint those weights back onto the photo and you get something like an attention map. Attention lets "
            "models relate any piece of information to any other: words to words, patches to patches, and words to "
            "patches. One caveat: this is an educational picture of the concept, not a peek inside ChatGPT's actual "
            "attention, which isn't something we can see directly.",
            [FadeIn(ph2)],
            [FadeIn(hm), FadeIn(lab[0])],
            [FadeIn(hm2), FadeIn(lab[1])],
            W(2, [FadeIn(disc, shift=UP * 0.2)]),
        )
        self.wipe(1.0)
