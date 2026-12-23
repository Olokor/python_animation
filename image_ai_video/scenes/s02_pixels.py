from scenes.common import *


class S02Pixels(BaseScene):
    """Computers don't see like humans: images are grids of numbers."""

    def construct(self):
        tag = section_tag(1, "Pixels are numbers")
        card = title_card(1, "Computers Don't See Like We Do", "Every photo is a grid of numbers")
        self.narrate(
            "Let's start with the most basic fact. A computer has never seen a person, a tree, or a park. "
            "Not once.",
            [FadeIn(card, shift=UP * 0.3)],
            [],
        )
        self.play(FadeOut(card), FadeIn(tag), run_time=0.7)

        name = "person_background.jpg"
        ph = photo(name, 5.6)
        face = META["person_background"]["face"]
        fu, fv = (face[0] + face[2]) / 2, (face[1] + face[3]) / 2
        self.narrate(
            "What you see as a face, it receives as a long list of numbers. Watch what happens when we zoom in.",
            [FadeIn(ph, scale=0.96)],
            [Circumscribe(ibox(ph, face, CYAN), color=CYAN, fade_out=True)],
        )

        # zoom: scale the photo around the face, then reveal the true pixel mosaic
        pt = ipt(ph, fu, fv)
        crop = [fu - 0.06, fv - 0.06, fu + 0.06, fv + 0.06]
        mosaic = patch_grid(name, cols=36, rows=36, cell=0.17, gap=0.012, crop=crop)
        coarse = patch_grid(name, cols=12, rows=12, cell=0.52, gap=0.04, crop=crop)
        self.narrate(
            "Closer. Closer. Eventually the smooth image breaks apart into tiny colored squares. "
            "These are pixels, the smallest building blocks of a digital image.",
            [ph.animate.scale(6, about_point=pt).shift(ORIGIN - pt)],
            [FadeIn(mosaic), FadeOut(ph)],
            [ReplacementTransform(mosaic, coarse)],
        )

        # one pixel -> RGB
        idx = 12 * 6 + 5
        target = coarse[idx]
        ring = Square(0.62, color=AMBER, stroke_width=5).move_to(target)
        rgb = image_array(name)
        h, w, _ = rgb.shape
        sample = rgb[int((crop[1] + crop[3]) / 2 * h), int((crop[0] + crop[2]) / 2 * w)]
        r, g, b = 255, 120, 80   # the spec's teaching example, shown as a clean demo pixel
        self.narrate(
            "Pick any single pixel. To us it's just a color. To the computer, it's three numbers: "
            "how much red, how much green, and how much blue.",
            [Create(ring)],
            [coarse.animate.set_opacity(0.15), ring.animate.scale(0.01).set_opacity(0)],
        )
        self.remove(ring)

        demo = Square(1.6, stroke_width=0, fill_color=rgb_to_color([r / 255, g / 255, b / 255]), fill_opacity=1)
        demo.shift(LEFT * 3.6)
        chans = VGroup()
        for label, col, val in [("RED", "#FF4D4D", r), ("GREEN", "#3DDC84", g), ("BLUE", "#4D8DFF", b)]:
            sq = Square(0.9, stroke_width=0, fill_color=col, fill_opacity=val / 255 * 0.9 + 0.1)
            num = Integer(0, color=INK, font_size=40)
            lab = T(label, 22, col, BOLD)
            bar_bg = Rectangle(width=3.2, height=0.22, stroke_width=0, fill_color=PANEL, fill_opacity=1)
            bar = Rectangle(width=3.2 * val / 255, height=0.22, stroke_width=0, fill_color=col, fill_opacity=1)
            bar.align_to(bar_bg, LEFT)
            row = VGroup(sq, VGroup(lab, num).arrange(DOWN, aligned_edge=LEFT, buff=0.1), VGroup(bar_bg, bar))
            row.arrange(RIGHT, buff=0.4)
            row.val = val
            chans.add(row)
        chans.arrange(DOWN, aligned_edge=LEFT, buff=0.45).shift(RIGHT * 2.0)
        self.narrate(
            "Say this pixel is a warm orange. That's red at two hundred fifty five, green at one hundred twenty, "
            "and blue at eighty. Each value runs from zero to two hundred fifty five, and mixing the three "
            "gives you every color on your screen.",
            [FadeOut(coarse), FadeIn(demo, scale=0.6)],
            [LaggedStart(*[FadeIn(c, shift=RIGHT * 0.3) for c in chans], lag_ratio=0.25)],
            W(2, [ChangeDecimalToValue(c[1][1], c.val) for c in chans]
              + [GrowFromEdge(c[2][1], LEFT) for c in chans]),
        )
        self.wipe()

        # image -> matrix of numbers (real red-channel values)
        small = photo(name, 3.6).shift(LEFT * 4.2)
        vals = pixel_values(name, fu - 0.02, fv, 6)[..., 0]
        mat = number_matrix(vals, 34, cell=0.8).shift(RIGHT * 2.2)
        arr = arrow(small.get_right(), mat.get_left() + LEFT * 0.1, CYAN)
        caption = T("red channel, real values from this photo", 20, MUTED).next_to(mat, DOWN, buff=0.35)
        self.narrate(
            "So the whole photo becomes a giant grid of numbers. These are the actual red values from a small "
            "patch of this image, straight from the file.",
            [FadeIn(small)],
            [GrowArrow(arr), FadeIn(mat[1:])],
            [LaggedStart(*[FadeIn(n, scale=0.5) for n in mat[0]], lag_ratio=0.03), FadeIn(caption)],
        )

        # stack three channels into a tensor
        layers = VGroup()
        for i, col in enumerate(["#4D8DFF", "#3DDC84", "#FF4D4D"]):
            L = Rectangle(width=3.0, height=2.3, stroke_color=col, stroke_width=3,
                          fill_color=col, fill_opacity=0.18).shift(RIGHT * (0.35 * i) + UP * (0.3 * i))
            layers.add(L)
        layers.move_to(RIGHT * 2.4)
        names_ = VGroup(*[T(n, 20, c, BOLD).next_to(layers[i], RIGHT, buff=0.15).align_to(layers[i], UP)
                          for i, (n, c) in enumerate([("B", "#4D8DFF"), ("G", "#3DDC84"), ("R", "#FF4D4D")])])
        shape = formula(r"\text{height} \times \text{width} \times 3", MUTED, 38).next_to(layers, DOWN, buff=0.45)
        self.narrate(
            "Do that for red, green, and blue, and stack the three grids. That's a color image to a computer: "
            "a block of numbers with a height, a width, and three channels.",
            [FadeOut(mat), FadeOut(caption), FadeOut(arr)],
            [LaggedStart(*[DrawBorderThenFill(l) for l in layers], lag_ratio=0.3), FadeIn(names_)],
            [Write(shape)],
        )
        self.wipe()

        pix = image_array("person.jpg")
        code = code_panel(
            'import numpy as np\n'
            'from PIL import Image\n\n'
            'image = Image.open("person.jpg").convert("RGB")\n'
            'pixels = np.array(image)\n\n'
            'print(pixels.shape)\n'
            'print(pixels[100, 100])', size=24).shift(UP * 0.6)
        out = VGroup(Text(str(pix.shape), font=MONO, font_size=24, color=MINT),
                     Text(str(pix[100, 100]), font=MONO, font_size=24, color=MINT))
        out.arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        term = RoundedRectangle(corner_radius=0.12, width=6.4, height=out.height + 0.5,
                                stroke_color=MINT, stroke_width=2, fill_color=BG, fill_opacity=1)
        out.move_to(term)
        termg = VGroup(term, out).next_to(code, DOWN, buff=0.35)
        note = T("(rows, columns, channels)   and one pixel's [R, G, B]", 20, MUTED).next_to(termg, DOWN, buff=0.2)
        self.narrate(
            "You can see this yourself in four lines of Python. Load the image with Pillow, turn it into a NumPy "
            "array, and print its shape. Rows, columns, three channels. Index any position and you get its "
            "red, green, and blue values back.",
            [FadeIn(code, shift=UP * 0.3)],
            [],
            [FadeIn(termg, shift=UP * 0.2)],
            [FadeIn(note)],
        )
        self.wipe()

        eq = formula(r"224 \times 224 \times 3 = 150{,}528", INK, 64)
        sub = T("numbers for one small, model-sized image", 26, MUTED).next_to(eq, DOWN, buff=0.35)
        warn = chip("Simplified view, not ChatGPT's internal representation", AMBER, 22).to_edge(DOWN, buff=0.7)
        self.narrate(
            "Even a tiny two hundred twenty four by two hundred twenty four image holds one hundred fifty "
            "thousand five hundred twenty eight numbers. One quick note though. This is the simplified starting "
            "point. Systems like ChatGPT prepare and encode images in their own ways, which we'll get to. "
            "But it all begins with numbers.",
            [Write(eq)],
            [FadeIn(sub, shift=UP * 0.2)],
            W(2, [FadeIn(warn, shift=UP * 0.2)]),
        )
        self.wipe(1.0)
