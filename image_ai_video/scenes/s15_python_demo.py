from scenes.common import *


CLIP_CODE = '''from transformers import pipeline

classifier = pipeline(
    "zero-shot-image-classification",
    model="openai/clip-vit-base-patch32"
)

result = classifier(
    "person.jpg",
    candidate_labels=[
        "a person holding a phone",
        "a person holding a book",
        "a person playing football",
        "a person standing outdoors"
    ]
)

print(result)'''

PSEUDO = '''original_image = load_image("person.jpg")
mask = identify_clothing(original_image)

edited_image = image_edit(
    image=original_image,
    mask=mask,
    prompt="Replace the shirt with a black formal suit"
)

save_image(edited_image)'''


class S15PythonDemo(BaseScene):
    """Build a tiny image-understanding system with CLIP."""

    def construct(self):
        card = title_card(13, "Build It Yourself in Python", "Zero-shot image classification with CLIP", AMBER)
        self.narrate(
            "Enough theory. Let's build a tiny image understanding system in Python, using a real pretrained "
            "vision language model.",
            [FadeIn(card, shift=UP * 0.3)],
            [],
        )
        tag = section_tag(13, "Python demo", AMBER)
        self.play(FadeOut(card), FadeIn(tag), run_time=0.7)

        code = code_panel(CLIP_CODE, 20).to_edge(LEFT, buff=0.5).shift(DOWN * 0.25)
        lines = code[1] if len(code) > 1 else code
        ph = photo("person.jpg", 2.6, AMBER).move_to([3.6, 1.4, 0])
        steps = VGroup(chip("1 load a pretrained model", CYAN, 18), chip("2 give it an image", BLUE, 18),
                       chip("3 give it candidate descriptions", VIOLET, 18), chip("4 get match scores", MINT, 18))
        steps.arrange(DOWN, aligned_edge=LEFT, buff=0.16).next_to(ph, DOWN, buff=0.4).set_x(3.6)
        self.narrate(
            "We use Hugging Face Transformers and OpenAI's CLIP model. First, create a zero shot image classification "
            "pipeline and load the pretrained model. Zero shot means we never trained it on our labels.",
            [FadeIn(code, shift=RIGHT * 0.3)],
            [FadeIn(steps[0])],
        )
        self.narrate(
            "Next, hand it an image, and a list of possible descriptions. A person holding a phone. Holding a book. "
            "Playing football. Standing outdoors. The model scores how well each description matches the image.",
            [FadeIn(ph), FadeIn(steps[1])],
            [FadeIn(steps[2])],
            [FadeIn(steps[3])],
        )
        self.wipe(keep=[tag])

        labels = ["a person holding a phone", "a person standing outdoors", "a person holding a book", "a person playing football"]
        scores = [0.58, 0.36, 0.04, 0.02]
        ph2 = photo("person.jpg", 2.8, AMBER).to_edge(LEFT, buff=0.7).shift(UP * 0.3)
        rows = VGroup()
        for lab, sc in zip(labels, scores):
            name = T(lab, 24, INK)
            bg = Rectangle(width=4.2, height=0.42, stroke_width=0, fill_color=PANEL, fill_opacity=1)
            bar = Rectangle(width=max(0.05, 4.2 * sc), height=0.42, stroke_width=0,
                            fill_color=MINT if sc == max(scores) else BLUE, fill_opacity=0.9).align_to(bg, LEFT)
            val = DecimalNumber(0, num_decimal_places=2, font_size=26, color=INK)
            row = VGroup(name, VGroup(bg, bar), val)
            name.move_to([0, 0, 0], aligned_edge=LEFT)
            VGroup(bg, bar).next_to(name, RIGHT, buff=0.3).move_to([4.5, 0, 0], aligned_edge=LEFT)
            val.next_to(bg, RIGHT, buff=0.25)
            row.score = sc
            rows.add(row)
        rows.arrange(DOWN, buff=0.4, aligned_edge=LEFT).next_to(ph2, RIGHT, buff=0.5)
        if rows.get_right()[0] > 6.8:
            rows.scale_to_fit_width(6.8 - rows.get_left()[0])
        note = T("Illustrative output. Your exact numbers will vary.", 20, MUTED).next_to(rows, DOWN, buff=0.5)
        self.narrate(
            "The output is a ranked list with a score for each description. The phone caption wins, standing outdoors "
            "comes second because that's also true, and the book and football options fall to almost zero. The model "
            "picked the best match between pixels and words.",
            [FadeIn(ph2), LaggedStart(*[FadeIn(r[0]) for r in rows], lag_ratio=0.15), FadeIn(VGroup(*[r[1][0] for r in rows]))],
            W(2, [GrowFromEdge(r[1][1], LEFT) for r in rows] + [ChangeDecimalToValue(r[2], r.score) for r in rows]),
            [Indicate(rows[0], color=MINT, scale_factor=1.04), FadeIn(note)],
        )
        self.wipe(keep=[tag])

        warn = VGroup(T("CLIP is a simplified example of image-text matching.", 28, AMBER, BOLD),
                      T("It is not ChatGPT's architecture.", 26, INK),
                      T("No conversation, no step by step visual reasoning, no image editing.", 24, MUTED)).arrange(DOWN, buff=0.3)
        self.narrate(
            "Let's be precise about what this is. CLIP is a simplified, educational example of image text matching. "
            "It is not the same architecture as ChatGPT. It can't hold a conversation, reason through a scene step by "
            "step, or edit an image. But it shows the core trick in about ten lines.",
            [FadeIn(warn[0], shift=UP * 0.2)],
            [FadeIn(warn[1], shift=UP * 0.2)],
            [FadeIn(warn[2], shift=UP * 0.2)],
            [],
        )
        self.wipe(keep=[tag])

        pc = code_panel(PSEUDO, 22, "CONCEPTUAL PSEUDOCODE  •  not a real API").shift(DOWN * 0.2)
        self.narrate(
            "And for editing, here's the shape of the workflow as pseudocode. Load the image, identify the clothing "
            "mask, call an edit function with the image, the mask, and a prompt, then save. This is conceptual. There is "
            "no universal image edit function. Real tools each have their own APIs.",
            [FadeIn(pc, shift=UP * 0.3)],
            [],
            [Circumscribe(pc, color=AMBER)],
            [],
        )
        self.wipe(1.0)
