from scenes.common import *


class S13HoldObject(BaseScene):
    """Making someone hold an object: spatial reasoning plus inpainting."""

    def construct(self):
        card = title_card(11, "Putting an Object in Someone's Hand", "Space, light, and occlusion", PINK)
        self.narrate(
            "Now the hardest edit in this video. Not replacing something that's already there, but adding something "
            "new that has to physically fit into the scene.",
            [FadeIn(card, shift=UP * 0.3)],
            [],
        )
        tag = section_tag(11, "Object insertion", PINK)
        self.play(FadeOut(card), FadeIn(tag), run_time=0.7)

        ph = photo("person_empty_hand.jpg", 5.0, PINK).shift(LEFT * 3.2 + DOWN * 0.25)
        m = META["person_empty_hand"]
        prompt = bubble("Make this person hold a smartphone.", AMBER, 4.6, 24).move_to([0.75, 2.2, 0], aligned_edge=LEFT)
        self.narrate(
            "This person is holding one hand forward, palm up. Empty. The instruction: make this person hold a smartphone.",
            [FadeIn(ph, shift=RIGHT * 0.3)],
            [FadeIn(prompt, shift=LEFT * 0.3)],
        )

        hp = ipt(ph, *m["hand"])
        ring = Circle(0.42, color=PINK, stroke_width=4).move_to(hp)
        cross = VGroup(Line(LEFT * 0.6, RIGHT * 0.6), Line(UP * 0.6, DOWN * 0.6)).set_stroke(PINK, 2).move_to(hp)
        coords = T(f"hand at ({m['hand'][0]:.2f}, {m['hand'][1]:.2f})", 20, PINK).next_to(ring, UP, buff=0.25)
        ang = Arc(radius=0.7, start_angle=0, angle=0.25, color=AMBER, stroke_width=4).move_arc_center_to(hp)
        ang_t = T("palm angle", 18, AMBER).next_to(ang, RIGHT, buff=0.1)
        steps_list = checklist(["Find the hand", "Measure its position", "Read its orientation",
                                "Generate the phone", "Blend it into the photo"], PINK, 22, "•", 0.22)
        steps_list.next_to(prompt, DOWN, buff=0.6).align_to(prompt, LEFT)
        for s_ in steps_list:
            s_.set_opacity(0.3)

        def on(i):
            return steps_list[i].animate.set_opacity(1)

        self.narrate(
            "First, the system needs spatial understanding. Where exactly is the hand? Which way is the palm facing? "
            "How big is it in the frame? A phone that's too large, or floating an inch above the fingers, instantly "
            "looks fake.",
            [FadeIn(steps_list), on(0), Create(ring), Create(cross)],
            [on(1), FadeIn(coords)],
            [on(2), Create(ang), FadeIn(ang_t)],
        )

        box = ibox(ph, m["hand_box"], PINK, stroke=2.5, fill=0.15)
        result = photo("person_hand_phone.jpg", 5.0, PINK).move_to(ph)
        glow = ring.copy().set_stroke(CYAN, 10, 0.4)
        self.narrate(
            "Then the system inpaints a region around the hand. It generates the phone at the right size and angle, "
            "and redraws the fingers so the thumb wraps over the edge. That overlap is called occlusion, and it's what "
            "makes the object look held instead of pasted on.",
            [on(3), FadeOut(VGroup(cross, coords, ang, ang_t)), Create(box)],
            W(2, [on(4), FadeIn(result), FadeOut(box)]),
            [Create(glow), Indicate(ring, color=CYAN)],
        )
        self.play(FadeOut(VGroup(ring, glow)), run_time=0.5)

        prompt2 = bubble("Make this person hold a bouquet of flowers.", AMBER, 4.6, 24).move_to(prompt, aligned_edge=LEFT)
        result2 = photo("person_hand_flowers.jpg", 5.0, PINK).move_to(ph)
        self.narrate(
            "Same photo, new request: a bouquet of flowers. Different shape, different grip, different colors, "
            "but the face, the shirt, and the park are untouched.",
            [FadeOut(prompt), FadeIn(prompt2)],
            W(2, [FadeIn(result2)]),
        )
        self.wipe(keep=[tag])

        trio = Group(photo("person_empty_hand.jpg", 2.6, MUTED), photo("person_hand_phone.jpg", 2.6, PINK),
                     photo("person_hand_flowers.jpg", 2.6, PINK)).arrange(RIGHT, buff=0.35).shift(UP * 1.2)
        needs = VGroup(chip("Spatial understanding", CYAN, 20), chip("Image conditioning", BLUE, 20),
                       chip("Object generation", VIOLET, 20), chip("Inpainting", PINK, 20),
                       chip("Lighting and shadows", AMBER, 20), chip("Perspective and occlusion", MINT, 20))
        needs.arrange_in_grid(2, 3, buff=(0.3, 0.3)).next_to(trio, DOWN, buff=0.6)
        self.narrate(
            "Realistic object insertion pulls everything together: spatial understanding, conditioning on the original "
            "image, generating the object, inpainting it, and matching lighting, shadows, perspective, and occlusion. "
            "The object has to agree with the hand, the camera angle, and the light in the scene.",
            [FadeIn(trio, lag_ratio=0.2)],
            W(2, [LaggedStart(*[FadeIn(n, scale=0.8) for n in needs], lag_ratio=0.15)]),
        )

        warn = VGroup(chip("extra or melted fingers", CORAL, 22), chip("objects floating or clipping", CORAL, 22),
                      chip("mismatched shadows", CORAL, 22)).arrange(RIGHT, buff=0.3).to_edge(DOWN, buff=0.5)
        self.narrate(
            "And it still goes wrong. Hands are famously difficult. You'll see extra fingers, objects that float or "
            "clip through skin, and shadows pointing the wrong way. Always zoom in before you trust an edit.",
            [FadeOut(needs), LaggedStart(*[FadeIn(w_, shift=UP * 0.2) for w_ in warn], lag_ratio=0.2)],
            [Indicate(trio[1].frame, color=CORAL, scale_factor=1.04)],
        )
        self.wipe(1.0)
