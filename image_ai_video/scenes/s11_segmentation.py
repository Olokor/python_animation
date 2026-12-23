from scenes.common import *


class S11Segmentation(BaseScene):
    """Background removal and image segmentation."""

    def construct(self):
        card = title_card(9, "Background Removal", "Segmentation: which pixels belong to what", CYAN)
        self.narrate(
            "Let's start editing with the most common trick of all: removing a background. It looks like magic, "
            "but it rests on one precise idea.",
            [FadeIn(card, shift=UP * 0.3)],
            [],
        )
        tag = section_tag(9, "Segmentation", CYAN)
        self.play(FadeOut(card), FadeIn(tag), run_time=0.7)

        ph = photo("person_background.jpg", 5.0).shift(DOWN * 0.2)
        det = ibox(ph, META["person_background"]["person"], PINK, "PERSON 0.98", 18, fill=0.03)
        mask = mask_overlay(ph, "person_background_mask.png", CYAN, 0.6)
        self.narrate(
            "Here's a person in front of a busy park. First, the system has to find the person. A bounding box is a "
            "start, but a box also contains trees and sky. We need something far more precise.",
            [FadeIn(ph)],
            [Create(det)],
            [Indicate(det, color=PINK)],
        )
        self.narrate(
            "That's segmentation. Instead of a box, the model decides for every single pixel: does this belong to the "
            "person, or not? The result is a mask, a perfect silhouette.",
            [FadeOut(det)],
            W(2, [FadeIn(mask)]),
        )

        # split into two layers, 3D-ish
        cut = ImageMobject(str(ASSETS / "person_cutout.png"))
        cut.height = ph.img.height
        cut.move_to(ph.img)
        bg = photo("park_background.jpg", 5.0).move_to(ph)
        fg_t = chip("FOREGROUND", CYAN, 20)
        bg_t = chip("BACKGROUND", MUTED, 20)
        self.add(bg, cut)
        self.remove(ph, mask)
        self.narrate(
            "With the mask, the image separates into two layers. The foreground subject, and everything behind it.",
            [bg.animate.scale(0.8).shift(UP * 0.6 + RIGHT * 2.2).set_opacity(0.55),
             cut.animate.shift(LEFT * 2.0 + DOWN * 0.2)],
            [FadeIn(fg_t.next_to(cut, DOWN, buff=0.05).shift(LEFT * 2.0 + DOWN * 0.2), shift=UP * 0.1),
             FadeIn(bg_t.move_to(RIGHT * 4.5 + UP * 2.9))],
        )

        chk = photo("person_transparent.jpg", 5.0).move_to(ph)
        self.narrate(
            "Throw the background away, and you get transparency, shown here as the classic checkerboard.",
            [FadeOut(bg), FadeOut(bg_t), FadeOut(fg_t), cut.animate.move_to(ph.img)],
            [FadeIn(chk)],
        )
        self.bring_to_front(chk)
        self.remove(cut)

        swaps = [("person_on_white.jpg", "white"), ("person_on_studio.jpg", "studio blue"), ("person_on_beach.jpg", "beach")]
        cur = chk
        steps = []
        for f, lab in swaps:
            nxt = photo(f, 5.0).move_to(ph)
            steps.append([FadeIn(nxt)])
            cur = nxt
        self.narrate(
            "Now drop in any background you like. Clean white for a product listing. A blue studio backdrop. Or a beach. "
            "Same person, same pixels, new world.",
            *steps,
            [],
        )
        self.wipe(keep=[tag])

        code = code_panel(
            'from rembg import remove\n'
            'from PIL import Image\n\n'
            'image = Image.open("person.jpg")\n'
            'result = remove(image)\n'
            'result.save("person_no_background.png")', 26)
        self.narrate(
            "You can do this yourself with the open source rembg library. Three meaningful lines: open the image, "
            "remove the background, save a transparent PNG. Under the hood, a segmentation network predicts the mask.",
            [FadeIn(code, shift=UP * 0.3)],
            [],
            [Circumscribe(code, color=CYAN)],
        )
        self.wipe(keep=[tag])

        # the four classic vision tasks
        h = 2.45
        names = [("Classification", "one label for the whole image"), ("Object detection", "boxes around things"),
                 ("Semantic segmentation", "every pixel gets a class"), ("Instance segmentation", "every object gets its own mask")]
        panels = Group(*[photo("kitchen.jpg", h, BLUE) for _ in range(4)]).arrange_in_grid(2, 2, buff=(0.6, 0.85))
        panels.shift(DOWN * 0.15)
        caps = VGroup(*[VGroup(T(n, 22, INK, BOLD), T(d, 17, MUTED)).arrange(DOWN, buff=0.06).next_to(p, DOWN, buff=0.1)
                        for (n, d), p in zip(names, panels)])
        m = META["kitchen"]
        o1 = chip("KITCHEN", AMBER, 22, 0.85).move_to(panels[0])
        o1[1].set_color(BG)
        o2 = VGroup(*[ibox(panels[1], b, CYAN, stroke=2) for b in m["cups_table"]], ibox(panels[1], m["person"], PINK, stroke=2))
        o3 = VGroup(*[ibox(panels[2], b, CYAN, stroke=0, fill=0.75) for b in m["cups_table"]])
        o4 = VGroup(*[ibox(panels[3], b, c, stroke=0, fill=0.8) for b, c in zip(m["cups_table"], [CORAL, MINT, AMBER])])
        self.narrate(
            "It helps to know the four classic vision tasks. Classification gives one label for the whole image. "
            "Detection draws boxes around objects. Semantic segmentation labels every pixel by class, so all cups "
            "share one color. Instance segmentation goes further and separates each individual cup.",
            [FadeIn(panels, lag_ratio=0.1), FadeIn(caps, lag_ratio=0.1)],
            [FadeIn(o1, scale=0.7)],
            [Create(o2)],
            [FadeIn(o3)],
            [FadeIn(o4)],
        )
        self.wipe(1.0)
