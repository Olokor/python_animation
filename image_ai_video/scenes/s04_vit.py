from scenes.common import *


def image_patches(name, cols, rows, height):
    """Cut a real image into cols x rows ImageMobjects laid out in place."""
    arr = image_array(name)
    h, w, _ = arr.shape
    ph_, pw_ = h // rows, w // cols
    cell_h = height / rows
    tiles = Group()
    for r in range(rows):
        for c in range(cols):
            crop = arr[r * ph_:(r + 1) * ph_, c * pw_:(c + 1) * pw_]
            t = ImageMobject(np.ascontiguousarray(crop))
            t.height = cell_h
            tiles.add(t)
    tiles.arrange_in_grid(rows=rows, cols=cols, buff=0)
    return tiles


class S04VisionTransformer(BaseScene):
    """Vision transformers: images as sequences of patch tokens."""

    def construct(self):
        card = title_card(3, "Vision Transformers", "Reading an image like a sentence", PINK)
        self.narrate(
            "In twenty twenty, researchers asked a bold question. What if we treated an image the way language "
            "models treat a sentence? That idea became the vision transformer.",
            [FadeIn(card, shift=UP * 0.3)],
            [],
        )
        tag = section_tag(3, "Vision transformers", PINK)
        self.play(FadeOut(card), FadeIn(tag), run_time=0.7)

        cols, rows = 8, 6
        ph = photo("person_background.jpg", 4.8)
        tiles = image_patches("person_background.jpg", cols, rows, 4.8).move_to(ph)
        gridlines = VGroup()
        img = ph.img
        for c in range(1, cols):
            x = img.get_left()[0] + img.width * c / cols
            gridlines.add(Line([x, img.get_top()[1], 0], [x, img.get_bottom()[1], 0], color=PINK, stroke_width=2))
        for r in range(1, rows):
            y = img.get_top()[1] - img.height * r / rows
            gridlines.add(Line([img.get_left()[0], y, 0], [img.get_right()[0], y, 0], color=PINK, stroke_width=2))
        self.narrate(
            "First, the image is cut into a grid of small square patches, like tiles on a floor.",
            [FadeIn(ph)],
            [Create(gridlines, lag_ratio=0.05)],
        )
        self.add(tiles)
        self.remove(ph)

        seq = tiles.copy()
        for t in seq:
            t.height = 0.52
        seq.arrange_in_grid(rows=3, cols=16, buff=0.07).move_to(UP * 0.6)
        self.narrate(
            "Then the patches are lined up in a row, one after another. The picture has become a sequence, "
            "just like words in a sentence. Each patch is now a token.",
            W(2, [FadeOut(gridlines)] + [tiles[i].animate.move_to(seq[i]).set(height=0.52) for i in range(len(tiles))]),
            [LaggedStart(*[Indicate(tiles[i], scale_factor=1.25, color=PINK) for i in range(0, 48, 3)], lag_ratio=0.05)],
        )

        # one patch -> embedding vector + position
        pick = tiles[19]
        big = pick.copy()
        self.add(big)
        vec = vector_bar(np.sin(np.linspace(0, 7, 16)) * 0.6 + 0.2, CYAN, 0.16, 1.1)
        proj = stage("Linear projection", BLUE, 3.0, 0.7, 20)
        pos = chip("+ position 20", AMBER, 22)
        slot = Rectangle(width=1.2 * big.width / big.height, height=1.2, stroke_width=0)
        row = Group(slot, proj, vec, pos).arrange(RIGHT, buff=0.55).to_edge(DOWN, buff=0.9)
        a1 = arrow(slot.get_right(), proj.get_left(), MUTED)
        a2 = arrow(proj.get_right(), vec.get_left(), MUTED)
        self.narrate(
            "Each patch gets flattened and projected into a vector, a list of numbers that summarizes what's in "
            "that tile. Then we add a position signal, so the model knows where in the picture each patch came from. "
            "Without it, a face in the corner and a face in the center would look identical.",
            [big.animate.set(height=1.2).move_to(slot)],
            [FadeIn(proj), GrowArrow(a1)],
            [GrowArrow(a2), GrowFromEdge(vec, DOWN)],
            [FadeIn(pos, shift=LEFT * 0.2)],
        )
        self.play(FadeOut(Group(big, proj, vec, pos, a1, a2)), run_time=0.6)

        eq = formula(r"\frac{224}{16}=14 \qquad 14 \times 14 = 196 \text{ patches}", INK, 44).to_edge(DOWN, buff=0.9)
        self.narrate(
            "In the original design, a two hundred twenty four pixel image cut into sixteen pixel patches gives "
            "a fourteen by fourteen grid. One hundred ninety six tokens.",
            [Write(eq)],
        )
        self.play(FadeOut(eq), run_time=0.5)

        # self-attention: every patch can look at every other patch
        anchor = tiles[19]
        # tile k came from grid cell (k // 8, k % 8); the person stands in columns 3 and 4
        def relevance(k):
            return 0.95 if k % 8 in (3, 4) and k // 8 >= 1 else 0.12
        links = VGroup(*[Line(anchor.get_center(), tiles[j].get_center(), color=PINK,
                              stroke_width=1 + 4 * relevance(j), stroke_opacity=relevance(j))
                         for j in range(48) if j != 19 and relevance(j) > 0.5])
        links2 = VGroup(*[Line(anchor.get_center(), tiles[j].get_center(), color=VIOLET,
                               stroke_width=1, stroke_opacity=0.25)
                          for j in range(0, 48, 3) if relevance(j) < 0.5])
        block = stage("Transformer layers  ×  N", VIOLET, 5.0, 0.8, 24).to_edge(DOWN, buff=0.7)
        self.narrate(
            "Now the transformer does its thing. Through a mechanism called self attention, every patch can look "
            "at every other patch and decide which ones matter to it. A patch showing part of a shirt can connect "
            "with patches showing an arm and a face, and together they add up to: a person.",
            [Create(links, lag_ratio=0.08)],
            [Create(links2, lag_ratio=0.08)],
            [FadeIn(block, shift=UP * 0.2)],
            [Indicate(anchor, color=PINK, scale_factor=1.4)],
        )

        feats = VGroup(*[token_strip(16, [CYAN, BLUE, VIOLET][k:] + [CYAN, BLUE, VIOLET][:k], 0.52)
                         for k in range(3)]).arrange(DOWN, buff=0.07).move_to(seq)
        feats2 = VGroup()
        out_tag = chip("visual features / visual tokens", CYAN, 24).next_to(block, UP, buff=0.4)
        self.narrate(
            "After many layers, each token no longer means this tile of pixels. It carries context from the "
            "whole image. These outputs are often called visual features or visual tokens, and they are what a "
            "multimodal model can actually reason over.",
            [FadeOut(links), FadeOut(links2)],
            W(2, [FadeOut(tiles), FadeIn(feats), FadeIn(feats2)]),
            [FadeIn(out_tag, shift=UP * 0.2)],
        )

        notes = VGroup(chip("patch size varies", MUTED, 20), chip("high-res images may be tiled into crops", MUTED, 20),
                       chip("encoders differ by model", MUTED, 20)).arrange(RIGHT, buff=0.3).to_edge(DOWN, buff=0.25)
        self.narrate(
            "Real systems vary. Patch sizes differ, and large images are often split into several crops so small "
            "details survive. But the core idea holds: pixels in, meaningful vectors out.",
            [FadeOut(block), FadeIn(notes, lag_ratio=0.3)],
            [],
        )
        self.wipe(1.0)
