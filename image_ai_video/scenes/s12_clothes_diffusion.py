from scenes.common import *


class S12ClothesDiffusion(BaseScene):
    """Changing clothes with AI, and how generative models make new pixels."""

    def construct(self):
        card = title_card(10, "Changing Clothes With AI", "Masks, conditioning, and generation", VIOLET)
        self.narrate(
            "Removing a background only deletes pixels. Changing someone's clothes means inventing new ones. "
            "This is where generative AI comes in.",
            [FadeIn(card, shift=UP * 0.3)],
            [],
        )
        tag = section_tag(10, "Editing clothing", VIOLET)
        self.play(FadeOut(card), FadeIn(tag), run_time=0.7)

        ph = photo("person_red_shirt.jpg", 4.6, VIOLET).shift(LEFT * 3.0 + DOWN * 0.3)
        prompt = bubble("Change the red T-shirt into a black formal suit. Preserve the person's face, pose, and background.",
                        AMBER, 4.6, 22).shift(RIGHT * 3.5 + UP * 1.2)
        self.narrate(
            "Here's our photo, and the instruction: change the red T-shirt into a black formal suit. Preserve the "
            "person's face, pose, and background.",
            [FadeIn(ph, shift=RIGHT * 0.3)],
            [FadeIn(prompt, shift=LEFT * 0.3)],
        )

        m = META["person_red_shirt"]
        mask = mask_overlay(ph, "person_red_shirt_cloth_mask.png", VIOLET, 0.65)
        keep = VGroup(ibox(ph, m["face"], MINT, "KEEP", 14), )
        rules = VGroup(
            VGroup(Square(0.3, fill_color=VIOLET, fill_opacity=0.7, stroke_width=0), T("change allowed", 22)).arrange(RIGHT, buff=0.2),
            VGroup(Square(0.3, fill_color=MINT, fill_opacity=0.0, stroke_color=MINT), T("must stay the same", 22)).arrange(RIGHT, buff=0.2),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(prompt, DOWN, buff=0.7)
        self.narrate(
            "Step one, find the clothing. A segmentation model marks every pixel of the shirt and sleeves. "
            "That becomes a mask, and the mask is the rule: change is allowed here, and only here. The face, the "
            "arms, the park, all of that must stay put.",
            [FadeIn(mask)],
            [FadeIn(rules[0])],
            [Create(keep), FadeIn(rules[1])],
        )
        self.wipe(keep=[tag])

        # five-stage strip
        h = 1.9
        files = ["person_red_shirt.jpg", "person_red_shirt.jpg", "person_red_shirt_masked.jpg", "diffusion_3.jpg", "person_suit.jpg"]
        labels = ["1  Original", "2  Segment", "3  Mask", "4  Generate", "5  Final"]
        strip = Group(*[photo(f, h, c) for f, c in zip(files, [MUTED, VIOLET, VIOLET, PINK, MINT])]).arrange(RIGHT, buff=0.2)
        strip.shift(UP * 0.4)
        over = mask_overlay(strip[1], "person_red_shirt_cloth_mask.png", VIOLET, 0.65)
        labs = VGroup(*[T(l, 20, MUTED).next_to(p, DOWN, buff=0.15) for l, p in zip(labels, strip)])
        arrs = VGroup(*[arrow(strip[i].get_right(), strip[i + 1].get_left(), MUTED, buff=0.02, sw=2) for i in range(4)])
        self.narrate(
            "Here's the whole edit in five stages. The original photo. The clothing segmentation. The masked region, "
            "effectively a hole where the shirt was. A generative model filling that hole with new content guided by "
            "the prompt. And the final photograph.",
            [FadeIn(strip[0]), FadeIn(labs[0])],
            [FadeIn(strip[1]), FadeIn(over), FadeIn(labs[1]), GrowArrow(arrs[0])],
            [FadeIn(strip[2]), FadeIn(labs[2]), GrowArrow(arrs[1])],
            [FadeIn(strip[3]), FadeIn(labs[3]), GrowArrow(arrs[2])],
            [FadeIn(strip[4]), FadeIn(labs[4]), GrowArrow(arrs[3])],
        )
        self.wipe(keep=[tag])

        before = photo("person_red_shirt.jpg", 4.4, MUTED).shift(LEFT * 3.3 + DOWN * 0.1)
        after = photo("person_suit.jpg", 4.4, MINT).shift(RIGHT * 3.3 + DOWN * 0.1)
        bl = T("BEFORE", 24, MUTED, BOLD).next_to(before, UP, buff=0.2)
        al = T("AFTER", 24, MINT, BOLD).next_to(after, UP, buff=0.2)
        fb = ibox(before, m["face"], AMBER, stroke=3)
        fa = ibox(after, m["face"], AMBER, stroke=3)
        same = T("identical", 22, AMBER).move_to(DOWN * 0.1)
        sline = DashedLine(fb.get_right(), fa.get_left(), color=AMBER)
        self.narrate(
            "Before and after. The suit is completely new. But the face, the pose, the trees, even the bench, are "
            "preserved. That's called image conditioning: the original photo guides the generator so it keeps "
            "everything you didn't ask to change.",
            [FadeIn(before), FadeIn(bl)],
            [FadeIn(after), FadeIn(al)],
            [Create(fb), Create(fa), Create(sline), FadeIn(same)],
            [],
        )
        self.wipe(keep=[tag])

        # diffusion
        frames = [photo(f"diffusion_{i}.jpg", 4.2, PINK) for i in range(6)]
        for f in frames:
            f.shift(LEFT * 3.1 + DOWN * 0.2)
        stepc = VGroup(T("denoising step", 22, MUTED), Integer(50, color=PINK, font_size=44)).arrange(DOWN, buff=0.12)
        stepc.next_to(frames[0], DOWN, buff=0.3)
        eq1 = T("Noise + Conditioning + Denoising  →  Image", 28, INK, BOLD).shift(RIGHT * 3.3 + UP * 1.6)
        if eq1.width > 6.4:
            eq1.scale_to_fit_width(6.4)
        eq2 = formula(r"x_t=\sqrt{\bar\alpha_t}\,x_0+\sqrt{1-\bar\alpha_t}\,\epsilon", INK, 40).shift(RIGHT * 3.3 + UP * 0.2)
        eq2_t = T("noise added during training", 20, MUTED).next_to(eq2, DOWN, buff=0.2)
        self.narrate(
            "So how does a model invent realistic pixels? One very successful family is diffusion models. "
            "During training, they watch real images get buried in random noise, step by step, and learn to "
            "undo it.",
            [FadeIn(frames[5]), FadeIn(eq1, shift=LEFT * 0.2)],
            [Write(eq2), FadeIn(eq2_t)],
        )
        self.narrate(
            "To generate, run it backwards. Start from pure noise. At every step the model removes a little noise, "
            "steered by the prompt and the original image. Fifty steps later, a coherent picture appears.",
            [FadeOut(frames[5]), FadeIn(frames[0]), FadeIn(stepc)],
            [FadeIn(frames[1]), ChangeDecimalToValue(stepc[1], 40)],
            [FadeIn(frames[2]), ChangeDecimalToValue(stepc[1], 28)],
            [FadeIn(frames[3]), ChangeDecimalToValue(stepc[1], 16)],
            [FadeIn(frames[4]), ChangeDecimalToValue(stepc[1], 6)],
            [FadeIn(frames[5]), ChangeDecimalToValue(stepc[1], 0)],
        )
        self.wipe(keep=[tag])

        fam = VGroup(chip("Diffusion", PINK, 28), chip("Flow-based", VIOLET, 28),
                     chip("Autoregressive", BLUE, 28), chip("Hybrids and others", MUTED, 28)).arrange_in_grid(2, 2, buff=0.4)
        note = T("Image editors don't all use diffusion. Approaches vary and keep evolving.", 24, MUTED).next_to(fam, DOWN, buff=0.6)
        self.narrate(
            "Important caveat. Diffusion is one approach, not the only one. Real image editing systems may use "
            "diffusion, flow based models, autoregressive models that generate images token by token, or hybrids. "
            "Which one a given product uses is often not disclosed.",
            [LaggedStart(*[FadeIn(f, scale=0.8) for f in fam], lag_ratio=0.2)],
            [FadeIn(note, shift=UP * 0.2)],
            [],
        )
        self.wipe(1.0)
