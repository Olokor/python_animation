from scenes.common import *


def sobel_map(name, size=(400, 300)):
    g = image_array(name, size).mean(2)
    kx = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], float)
    ky = kx.T
    pad = np.pad(g, 1, mode="edge")
    gx = sum(kx[i, j] * pad[i:i + g.shape[0], j:j + g.shape[1]] for i in range(3) for j in range(3))
    gy = sum(ky[i, j] * pad[i:i + g.shape[0], j:j + g.shape[1]] for i in range(3) for j in range(3))
    mag = np.sqrt(gx ** 2 + gy ** 2)
    mag = np.clip(mag / np.percentile(mag, 99) * 255, 0, 255)
    rgb = np.stack([mag * 0.13, mag * 0.83, mag * 0.93], -1).astype(np.uint8)  # cyan glow
    return rgb


class S03DeepLearning(BaseScene):
    """How deep learning learns to recognize images (CNNs)."""

    def construct(self):
        card = title_card(2, "How Machines Learn to Recognize", "Neural networks and convolution", VIOLET)
        self.narrate(
            "So we have numbers. How do numbers become the idea of a dog? That's the job of a neural network.",
            [FadeIn(card, shift=UP * 0.3)],
            [],
        )
        tag = section_tag(2, "Deep learning", VIOLET)
        self.play(FadeOut(card), FadeIn(tag), run_time=0.7)

        dog = photo("dog.jpg", 2.6).to_edge(LEFT, buff=0.6)
        net = neural_net((5, 7, 7, 5, 3), width=6.2, height=3.8).shift(RIGHT * 0.6)
        out = chip("DOG", MINT, 30).next_to(net, RIGHT, buff=0.5)
        a_in = arrow(dog.get_right(), net.get_left(), CYAN)
        self.narrate(
            "A neural network is layers of simple units, loosely inspired by neurons. Each one takes in numbers, "
            "weighs them, adds them up, and passes a signal forward. The weights aren't written by hand. "
            "They're learned from millions of labeled examples.",
            [FadeIn(dog, shift=RIGHT * 0.3)],
            [Create(net.edges, lag_ratio=0.002), LaggedStart(*[FadeIn(l) for l in net.layers], lag_ratio=0.2)],
            [GrowArrow(a_in)],
            W(2, [fire_net(net, CYAN)]),
            [FadeIn(out, scale=0.6)],
        )
        self.wipe(keep=[tag])

        # feature hierarchy
        labels = ["Pixels", "Edges", "Textures", "Shapes", "Objects", "Meaning"]
        boxes, arrows = flow_chain(labels, [CYAN, BLUE, VIOLET, PINK, MINT, AMBER],
                                   width=1.75, height=0.75, buff=0.42, size=20)
        boxes.shift(UP * 1.2)
        arrows = VGroup(*[arrow(boxes[i], boxes[i + 1], MUTED) for i in range(5)])
        icons = VGroup(
            patch_grid("dog.jpg", 5, 4, 0.22, 0.02),
            VGroup(*[Line(LEFT * 0.4, RIGHT * 0.4, color=BLUE).rotate(a) for a in (0, PI / 4, PI / 2, -PI / 4)]).arrange(RIGHT, buff=0.08),
            VGroup(*[Line(UL * 0.2, DR * 0.2, color=VIOLET, stroke_width=2).shift(RIGHT * 0.12 * k) for k in range(7)]),
            VGroup(Circle(0.25, color=PINK), Triangle(color=PINK).scale(0.25)).arrange(RIGHT, buff=0.1),
            VGroup(chip("eye", MINT, 14), chip("fur", MINT, 14), chip("wheel", MINT, 14)).arrange(DOWN, buff=0.06),
            chip("a dog on a chair", AMBER, 14),
        )
        for ic, b in zip(icons, boxes):
            ic.next_to(b, DOWN, buff=0.45)
        brace = Brace(VGroup(boxes[1], boxes[2]), DOWN, color=BLUE).next_to(icons[1:3], DOWN, buff=0.25)
        bt = T("early layers", 20, BLUE).next_to(brace, DOWN, buff=0.1)
        brace2 = Brace(VGroup(boxes[3], boxes[4]), DOWN, color=MINT).next_to(icons[3:5], DOWN, buff=0.25)
        bt2 = T("deeper layers", 20, MINT).next_to(brace2, DOWN, buff=0.1)
        self.narrate(
            "Here's the beautiful part. Trained networks tend to build understanding in layers. Early layers "
            "react to simple edges and lines. Middle layers combine those into textures and parts, like fur, "
            "an eye, or a wheel. Deeper layers combine parts into whole objects, and eventually into meaning: "
            "a dog sitting on a chair.",
            [LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in boxes[:1]]), FadeIn(icons[0])],
            [FadeIn(boxes[1:3]), GrowArrow(arrows[0]), GrowArrow(arrows[1]), FadeIn(icons[1:3]),
             GrowFromCenter(brace), FadeIn(bt)],
            [FadeIn(boxes[3:5]), GrowArrow(arrows[2]), GrowArrow(arrows[3]), FadeIn(icons[3:5]),
             GrowFromCenter(brace2), FadeIn(bt2)],
            [FadeIn(boxes[5]), GrowArrow(arrows[4]), FadeIn(icons[5], scale=0.6)],
        )
        self.wipe(keep=[tag])

        # convolution walkthrough on real (downsampled) pixel values
        g = image_array("dog.jpg", (12, 9)).mean(2)[1:8, 3:10] / 255.0
        cell = 0.55
        grid = VGroup(*[VGroup(Square(cell, stroke_color=BLUE, stroke_width=1,
                                      fill_color=rgb_to_color([v, v, v]), fill_opacity=1))
                        for v in g.flatten()]).arrange_in_grid(7, 7, buff=0)
        grid.shift(LEFT * 3.3 + DOWN * 0.3)
        K = np.array([[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]])
        kernel = Square(cell * 3, color=AMBER, stroke_width=5, fill_color=AMBER, fill_opacity=0.12)
        kvals = VGroup(*[T(str(v), 18, AMBER, BOLD) for v in K.flatten()]).arrange_in_grid(3, 3, buff=0.28)
        kgroup = VGroup(kernel, kvals.move_to(kernel))
        ktitle = T("filter K", 20, AMBER).next_to(grid, UP, buff=0.3).align_to(grid, LEFT)
        conv = np.array([[(g[i:i + 3, j:j + 3] * K).sum() for j in range(5)] for i in range(5)])
        cn = (conv - conv.min()) / (np.ptp(conv) + 1e-6)
        fmap = VGroup(*[Square(cell, stroke_color=CYAN, stroke_width=1,
                               fill_color=interpolate_color(ManimColor(BG), ManimColor(CYAN), v), fill_opacity=1)
                        for v in cn.flatten()]).arrange_in_grid(5, 5, buff=0).shift(RIGHT * 3.0 + DOWN * 0.3)
        ftitle = T("feature map Y", 20, CYAN).next_to(fmap, UP, buff=0.3).align_to(fmap, LEFT)
        eq = formula(r"Y(i,j)=\sum_m\sum_n X(i{+}m,\,j{+}n)\,K(m,n)", INK, 38).to_edge(DOWN, buff=0.45)

        def kpos(i, j):
            return grid[(i + 1) * 7 + (j + 1)].get_center()

        kgroup.move_to(kpos(0, 0))
        moves = [AnimationGroup(kgroup.animate.move_to(kpos(i, j)), FadeIn(fmap[i * 5 + j]), run_time=0.3)
                 for i in range(5) for j in range(5)]
        self.narrate(
            "For years the champion architecture was the convolutional neural network, or CNN. Its core trick is "
            "a small filter, here three by three, that slides across the image. At every position it multiplies "
            "the pixels underneath by its own weights and adds them up. This particular filter responds to "
            "vertical edges, so the output, called a feature map, lights up wherever the brightness changes "
            "from left to right.",
            [FadeIn(grid), FadeIn(ktitle)],
            [FadeIn(kgroup, scale=1.3), FadeIn(ftitle)],
            W(4, [Succession(*moves)]),
            [Write(eq)],
        )
        self.wipe(keep=[tag])

        # real feature map on the dog photo
        dogp = photo("dog.jpg", 3.4).shift(LEFT * 3.3 + UP * 0.4)
        edges = ImageMobject(sobel_map("dog.jpg"))
        edges.height = 3.4
        edges.shift(RIGHT * 3.3 + UP * 0.4)
        eframe = SurroundingRectangle(edges, buff=0.04, color=CYAN, corner_radius=0.08)
        arr = arrow(dogp.get_right(), edges.get_left(), AMBER)
        arr_t = T("edge filters", 20, AMBER).next_to(arr, UP, buff=0.12)
        self.narrate(
            "Run real edge filters over the whole dog photo, and this is the feature map you get. "
            "The outlines of the ears, the chair, the collar. A trained network learns hundreds of filters like "
            "this on its own, then stacks layer after layer of them.",
            [FadeIn(dogp)],
            [GrowArrow(arr), FadeIn(arr_t)],
            W(2, [FadeIn(edges), Create(eframe)]),
        )

        boxes, arrows = flow_chain(["Input", "Convolution", "Feature maps", "Pooling", "Classify"],
                                   [CYAN, AMBER, BLUE, VIOLET, MINT], width=2.15, height=0.72, buff=0.4, size=20)
        boxes.to_edge(DOWN, buff=0.7)
        arrows = VGroup(*[arrow(boxes[i], boxes[i + 1], MUTED) for i in range(4)])
        self.narrate(
            "The classic CNN recipe: input image, convolution, feature maps, pooling to shrink and summarize, "
            "and finally a classifier that says, that's a dog.",
            [LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in boxes], lag_ratio=0.2)],
            [LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.2)],
            [pulses(arrows, MINT), Indicate(boxes[-1], color=MINT)],
        )
        self.wipe(keep=[tag])

        hist = VGroup(chip("CNNs", BLUE, 30), T("→", 40, MUTED), chip("Vision Transformers", VIOLET, 30),
                      T("+", 40, MUTED), chip("other visual encoders", PINK, 30)).arrange(RIGHT, buff=0.35)
        note = T("CNNs shaped computer vision history. Modern multimodal models often use newer designs.",
                 22, MUTED).next_to(hist, DOWN, buff=0.6)
        self.narrate(
            "CNNs are a huge part of computer vision history, and they're still everywhere. But modern multimodal "
            "models often use different visual encoders, especially vision transformers. So let's look at those next.",
            [FadeIn(hist[0], scale=0.7)],
            [FadeIn(hist[1:3], shift=RIGHT * 0.3)],
            [FadeIn(hist[3:]), FadeIn(note, shift=UP * 0.2)],
        )
        self.wipe(1.0)
