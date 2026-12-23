from scenes.common import *


class S14Generative(BaseScene):
    """Image-to-image generation, latent space, inpainting and outpainting."""

    def construct(self):
        card = title_card(12, "How Generative AI Transforms Images", "Image to image, latent space, in and outpainting", VIOLET)
        self.narrate(
            "Zoom out and every edit we've seen is a version of one capability: image to image generation. "
            "You give the model an image and a goal, and it produces a new image.",
            [FadeIn(card, shift=UP * 0.3)],
            [],
        )
        tag = section_tag(12, "Image to image", VIOLET)
        self.play(FadeOut(card), FadeIn(tag), run_time=0.7)

        center = photo("person_background.jpg", 2.4, INK).shift(DOWN * 0.15)
        variants = [("person_cartoon.jpg", "cartoon", "ul"), ("person_night.jpg", "day to night", "ur"),
                    ("person_suit.jpg", "casual to formal", "l"), ("room_futuristic.jpg", "room to futuristic", "r"),
                    ("person_on_beach.jpg", "park to beach", "d")]
        pos = {"ul": LEFT * 4.6 + UP * 1.9, "ur": RIGHT * 4.6 + UP * 1.9, "l": LEFT * 4.6 + DOWN * 1.3,
               "r": RIGHT * 4.6 + DOWN * 1.3, "d": DOWN * 2.85}
        cards = Group()
        arrows = VGroup()
        for f, lab, d in variants:
            p = photo(f, 1.75, VIOLET).move_to(pos[d])
            t = T(lab, 18, MUTED).next_to(p, DOWN, buff=0.08)
            if d == "d":
                t.next_to(p, RIGHT, buff=0.2)
            cards.add(Group(p, t))
            arrows.add(arrow(center.get_center(), p.get_center(), VIOLET, buff=1.35, sw=2.5))
        room = photo("room.jpg", 1.2, MUTED).next_to(cards[3][0], LEFT, buff=0.35)
        self.narrate(
            "One photograph, many transformations. Photorealistic to cartoon. Day to night. Casual clothes to formal. "
            "An ordinary room into a futuristic one. A park into a beach. Each output keeps chosen things, the person's "
            "identity, the pose, the layout, and changes the rest.",
            [FadeIn(center, scale=0.9)],
            [GrowArrow(arrows[0]), FadeIn(cards[0])],
            [GrowArrow(arrows[1]), FadeIn(cards[1])],
            [GrowArrow(arrows[2]), FadeIn(cards[2])],
            [GrowArrow(arrows[3]), FadeIn(cards[3]), FadeIn(room)],
            [GrowArrow(arrows[4]), FadeIn(cards[4])],
        )
        self.wipe(keep=[tag])

        ins = VGroup(chip("Text prompt", AMBER, 22), chip("Reference image", CYAN, 22), chip("Mask", VIOLET, 22))
        ins.arrange(DOWN, buff=0.45).to_edge(LEFT, buff=0.7)
        lat = stage("Latent\nrepresentation", BLUE, 2.6, 1.3, 22).shift(LEFT * 0.6)
        gen = stage("Generative model", PINK, 2.8, 1.0, 22).shift(RIGHT * 2.7)
        outp = photo("person_night.jpg", 1.7, PINK).to_edge(RIGHT, buff=0.5)
        a_in = VGroup(*[arrow(i.get_right(), lat.get_left(), MUTED) for i in ins])
        a2 = arrow(lat.get_right(), gen.get_left(), BLUE)
        a3 = arrow(gen.get_right(), outp.get_left(), PINK)
        self.narrate(
            "Under the hood, three kinds of input usually steer the result. A text prompt says what you want. A reference "
            "image says what to keep. A mask says where change is allowed. Many systems don't work on raw pixels at all, "
            "but on a compressed latent representation, a compact numerical summary of the image. The generator works "
            "there, then decodes back to pixels.",
            [LaggedStart(*[FadeIn(i, shift=RIGHT * 0.2) for i in ins], lag_ratio=0.3)],
            [LaggedStart(*[GrowArrow(a) for a in a_in], lag_ratio=0.2), FadeIn(lat)],
            [GrowArrow(a2), FadeIn(gen)],
            [GrowArrow(a3), FadeIn(outp)],
            [pulses([*a_in, a2, a3], CYAN)],
        )
        self.wipe(keep=[tag])

        # latent space walk
        axes = ThreeDAxes(x_range=[-3, 3], y_range=[-3, 3], z_range=[-2, 2], x_length=5.5, y_length=4.2, z_length=3)
        axes.rotate(-0.5, UP).rotate(0.35, RIGHT).shift(RIGHT * 2.3 + DOWN * 0.2)
        rng = np.random.default_rng(9)
        cloud = VGroup(*[Dot(axes.c2p(*rng.normal(0, 1.2, 3)), radius=0.035, color=BLUE).set_opacity(0.5) for _ in range(90)])
        p_day = axes.c2p(-2, -1, 0.5)
        p_night = axes.c2p(2, 1.2, -0.5)
        d_day = Dot(p_day, radius=0.11, color=AMBER)
        d_night = Dot(p_night, radius=0.11, color=VIOLET)
        l_day = T("day", 20, AMBER).next_to(d_day, DOWN, buff=0.1)
        l_night = T("night", 20, VIOLET).next_to(d_night, UP, buff=0.1)
        path = Line(p_day, p_night, color=INK, stroke_width=2).set_opacity(0.6)
        mover = Dot(p_day, radius=0.13, color=CYAN)
        img_day = photo("person_background.jpg", 3.2, AMBER).to_edge(LEFT, buff=0.7).shift(DOWN * 0.2)
        img_night = photo("person_night.jpg", 3.2, VIOLET).move_to(img_day)
        lab = T("latent space (a conceptual picture)", 20, MUTED).next_to(axes, UP, buff=0.1)
        self.narrate(
            "You can imagine that latent space as a huge multi dimensional map where similar images sit close together. "
            "Here's a simplified three dimensional sketch. Real latent spaces have thousands of dimensions. Moving from "
            "one point to another changes the image gradually, while other characteristics stay put. Slide from day "
            "toward night, and the lighting shifts while the person stays the same.",
            [Create(axes), FadeIn(lab), FadeIn(cloud, lag_ratio=0.01)],
            [FadeIn(d_day), FadeIn(l_day), FadeIn(d_night), FadeIn(l_night), FadeIn(img_day)],
            [Create(path), FadeIn(mover)],
            W(2, [MoveAlongPath(mover, path), FadeIn(img_night)]),
        )
        self.wipe(keep=[tag])

        # inpainting vs outpainting
        h = 3.0
        inp_a = photo("landscape.jpg", h, VIOLET).shift(LEFT * 3.5 + DOWN * 0.1)
        car = ibox(inp_a, META["landscape"]["car"], VIOLET, stroke=3, fill=0.85)
        inp_b = photo("landscape_nocar.jpg", h, VIOLET).move_to(inp_a)
        t_in = VGroup(T("Inpainting", 30, VIOLET, BOLD), T("fill a region inside the image", 20, MUTED)).arrange(DOWN, buff=0.1)
        t_in.next_to(inp_a, UP, buff=0.3)
        arr = image_array("landscape.jpg")
        H_, W_, _ = arr.shape
        crop = ImageMobject(np.ascontiguousarray(arr[H_ // 4: 3 * H_ // 4, W_ // 4: 3 * W_ // 4]))
        crop.height = h / 2
        crop.move_to(RIGHT * 3.5 + DOWN * 0.1)
        cframe = SurroundingRectangle(crop, buff=0, color=CYAN, stroke_width=3)
        full = photo("landscape.jpg", h, MINT).move_to(crop)
        t_out = VGroup(T("Outpainting", 30, MINT, BOLD), T("extend beyond the original edges", 20, MUTED)).arrange(DOWN, buff=0.1)
        t_out.next_to(full, UP, buff=0.3)
        self.narrate(
            "Two last terms you'll hear constantly. Inpainting means filling or changing a selected region inside an "
            "image. Mask the car, and the model paints in the grass and water that might have been behind it.",
            [FadeIn(inp_a), FadeIn(t_in)],
            [FadeIn(car)],
            [FadeIn(inp_b), FadeOut(car)],
        )
        self.narrate(
            "Outpainting goes the other way. It extends an image beyond its original borders, inventing the mountains "
            "and fields that the camera never captured.",
            [FadeIn(crop), Create(cframe), FadeIn(t_out)],
            W(2, [FadeIn(full)]),
            [cframe.animate.set_stroke(CYAN, 4)],
        )
        self.bring_to_front(cframe)
        self.wipe(1.0)

