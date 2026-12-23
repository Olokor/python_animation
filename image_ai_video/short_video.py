"""
2-minute vertical short (9:16, 1080x1920, 30 fps).

A separate composition built for phones: big type, close-up visuals,
everything centered. Render with:
    manim -qh short_video.py ShortVideo
(the config below overrides resolution and frame rate for this file only)
"""

from manim import config

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 30

from scenes.common import *  # noqa: E402  (must come after the config above)
from scenes.s04_vit import image_patches  # noqa: E402


class ShortVideo(BaseScene):
    def construct(self):
        # 0:00 hook ---------------------------------------------------------
        ph = photo("person.jpg", 5.4).shift(UP * 2.2)
        q = T("What is this", 64, INK, BOLD)
        q2 = T("person doing?", 64, CYAN, BOLD)
        qg = VGroup(q, q2).arrange(DOWN, buff=0.2).shift(DOWN * 2.6)
        self.narrate(
            "How can ChatGPT look at your photograph and tell you exactly what's happening in it? You upload a picture, ask a question, and a second later it answers.",
            [FadeIn(ph, scale=0.9)],
            [FadeIn(qg, shift=UP * 0.3)],
        )
        ans = bubble("Standing outdoors, blue shirt, holding a smartphone.", VIOLET, 7.4, 34).shift(DOWN * 2.6)
        m = META["person"]
        hx, hy = m["hand"]
        boxes = VGroup(ibox(ph, m["torso"], BLUE, "SHIRT", 26), ibox(ph, [hx - 0.045, hy - 0.08, hx + 0.035, hy + 0.03], PINK, "PHONE", 26))
        self.narrate(
            "Standing outdoors, wearing a blue shirt, and holding a smartphone. Every detail is right. So what actually happened in that one second? Let's break it down in four steps.",
            [FadeOut(qg), FadeIn(ans, shift=UP * 0.2)],
            [Create(boxes)],
        )
        self.wipe(0.6)

        # 0:15 pixels -------------------------------------------------------
        name = "person_background.jpg"
        face = META["person_background"]["face"]
        fu, fv = (face[0] + face[2]) / 2, (face[1] + face[3]) / 2
        crop = [fu - 0.06, fv - 0.06, fu + 0.06, fv + 0.06]
        big = photo(name, 6.0).shift(UP * 2.0)
        mosaic = patch_grid(name, 10, 10, 0.72, 0.05, crop).shift(UP * 2.0)
        head = T("A photo is just numbers", 52, INK, BOLD).shift(DOWN * 3.0)
        rgb = VGroup(chip("R 255", "#FF4D4D", 44), chip("G 120", "#3DDC84", 44), chip("B 80", "#4D8DFF", 44)).arrange(RIGHT, buff=0.3)
        rgb.next_to(head, DOWN, buff=0.6)
        self.narrate(
            "Step one. The computer never sees a face. Zoom in and the photo breaks into tiny squares called pixels, and "
            "every pixel is just three numbers: how much red, green, and blue. A small photo is over a hundred thousand numbers.",
            [FadeIn(big)],
            [FadeIn(mosaic), FadeOut(big), FadeIn(head, shift=UP * 0.2)],
            [LaggedStart(*[FadeIn(c, scale=0.6) for c in rgb], lag_ratio=0.25)],
        )
        self.wipe(0.6)

        # 0:35 deep learning ------------------------------------------------
        tiles = image_patches(name, 6, 4, 4.8).shift(UP * 4.0)
        net = neural_net((4, 6, 6, 4), width=7.2, height=4.4).shift(DOWN * 1.2)
        lab = T("patches → features → meaning", 40, VIOLET, BOLD).to_edge(DOWN, buff=1.6)
        self.narrate(
            "Step two. A neural network called a vision encoder cuts the image into patches, like tiles, and passes them "
            "through layer after layer. Early layers spot edges and colors. Deeper layers recognize faces, shirts, and trees. "
            "It learned all this from millions of images paired with text.",
            [FadeIn(tiles, lag_ratio=0.05)],
            [Create(net.edges, lag_ratio=0.002), FadeIn(net.layers)],
            [fire_net(net, CYAN), FadeIn(lab, shift=UP * 0.2)],
        )
        self.wipe(0.6)

        # 0:55 multimodal ---------------------------------------------------
        img = photo("person_red_shirt.jpg", 4.2).shift(UP * 4.6)
        qtext = chip("What color is the shirt?", AMBER, 40).shift(UP * 1.6)
        model = stage("Multimodal model", MINT, 7.4, 1.6, 46).shift(DOWN * 1.4)
        a1 = arrow(img.get_bottom(), model.get_top() + LEFT * 1.5, CYAN)
        a2 = arrow(qtext.get_bottom(), model.get_top() + RIGHT * 1.5, AMBER)
        out = T("\"The shirt is red.\"", 56, CORAL, BOLD).shift(DOWN * 4.3)
        self.narrate(
            "Step three. The image, now a sequence of visual tokens, goes into the same model as your question. Through a "
            "mechanism called attention, the word shirt links directly to the shirt in the picture. Then the answer is "
            "written one word at a time.",
            [FadeIn(img), FadeIn(qtext)],
            [FadeIn(model), GrowArrow(a1), GrowArrow(a2)],
            [pulses([a1, a2], CYAN), FadeIn(out, shift=UP * 0.3)],
        )
        self.wipe(0.6)

        # 1:15 editing ------------------------------------------------------
        title = T("And it can edit", 60, VIOLET, BOLD).to_edge(UP, buff=1.4)
        demos = [("person_background.jpg", "person_transparent.jpg", "Remove background"),
                 ("person_red_shirt.jpg", "person_suit.jpg", "Change clothes"),
                 ("person_empty_hand.jpg", "person_hand_phone.jpg", "Add a phone")]
        self.narrate("Step four is where it gets wild. Generative AI doesn't just read the photo. It can change it.", [FadeIn(title, shift=DOWN * 0.2)])
        for a, b, lab_ in demos:
            p0 = photo(a, 5.6, VIOLET).shift(UP * 0.3)
            p1 = photo(b, 5.6, MINT).move_to(p0)
            l = T(lab_, 52, INK, BOLD).next_to(p0, DOWN, buff=0.6)
            texts = {"Remove background": "A segmentation mask finds the person, and the background disappears.",
                     "Change clothes": "Mask the shirt, and a generative model paints a suit that fits.",
                     "Add a phone": "Find the hand, then generate a phone with the right angle and grip."}
            self.narrate(texts[lab_], [FadeIn(p0), FadeIn(l, shift=UP * 0.2)], W(1.4, [FadeIn(p1)]))
            self.play(FadeOut(Group(p0, p1, l)), run_time=0.4)
        self.wipe(0.6)

        # 1:40 conclusion ---------------------------------------------------
        c1 = T("AI doesn't just understand", 46, INK)
        c2 = T("the images you upload.", 46, INK)
        c3 = T("It can transform them.", 54, CYAN, BOLD)
        cg = VGroup(c1, c2, c3).arrange(DOWN, buff=0.3).shift(UP * 1.6)
        cta = VGroup(T("Watch the full", 40, MUTED), T("25-minute explanation", 48, PINK, BOLD),
                     T("on YouTube", 40, MUTED)).arrange(DOWN, buff=0.2).shift(DOWN * 3.0)
        self.narrate(
            "AI doesn't just understand the images you upload. Generative AI can also help transform them. "
            "Watch the full twenty five minute explanation on YouTube.",
            [FadeIn(c1), FadeIn(c2)],
            [FadeIn(c3, shift=UP * 0.2)],
            [FadeIn(cta, shift=UP * 0.3)],
        )
        self.beat(1.5)
        self.wipe(1.0)
