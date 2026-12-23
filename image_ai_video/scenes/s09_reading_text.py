from scenes.common import *


class S09ReadingText(BaseScene):
    """Reading text inside images: receipts, signs, charts."""

    def construct(self):
        card = title_card(8, "Reading Text in Images", "Receipts, signs, screenshots, charts", MINT)
        self.narrate(
            "Some of the most useful things people upload aren't scenes at all. They're receipts, screenshots, "
            "signs, and charts. That means the model has to read.",
            [FadeIn(card, shift=UP * 0.3)],
            [],
        )
        tag = section_tag(8, "Reading text", MINT)
        self.play(FadeOut(card), FadeIn(tag), run_time=0.7)

        ph = photo("receipt.jpg", 5.6, MINT).to_edge(LEFT, buff=0.35).shift(DOWN * 0.3)
        lines = META["receipt"]["lines"]
        boxes = VGroup(*[ibox(ph, l["box"], MINT, stroke=2, fill=0.06) for l in lines])
        self.narrate(
            "Reading text from images used to be a separate tool called optical character recognition, or OCR. "
            "It found text regions, then guessed each character. Modern multimodal models can often read text "
            "directly, as part of understanding the whole image.",
            [FadeIn(ph, shift=RIGHT * 0.3)],
            W(2, [LaggedStart(*[Create(b) for b in boxes], lag_ratio=0.12)]),
            [],
        )

        items = [("Cappuccino", "2,500"), ("Croissant", "1,800"), ("Orange juice", "1,500"), ("Water", "1,0?0")]
        table = VGroup()
        for i, (name, price) in enumerate(items):
            n_ = T(name, 26).move_to([0, -i * 0.6, 0], aligned_edge=LEFT)
            p_ = T(price, 26, CYAN if "?" not in price else AMBER)
            p_.move_to([4.6, -i * 0.6, 0], aligned_edge=RIGHT)
            table.add(VGroup(n_, p_))
        total = VGroup(T("TOTAL", 28, INK, BOLD).move_to([0, 0, 0], aligned_edge=LEFT),
                       T("6,800", 28, MINT, BOLD).move_to([4.6, 0, 0], aligned_edge=RIGHT))
        panel_items = VGroup(table, Line(LEFT, RIGHT, color=MUTED).set_width(4.6), total).arrange(DOWN, buff=0.35)
        panel_items.shift(RIGHT * 3.2 + UP * 0.6)
        hdr = T("extracted", 22, MUTED).next_to(panel_items, UP, buff=0.35)
        self.narrate(
            "Ask what you spent, and it pulls the receipt into structured information. Items, prices, and the total.",
            [FadeIn(hdr), LaggedStart(*[FadeIn(r, shift=LEFT * 0.3) for r in table], lag_ratio=0.2)],
            [FadeIn(panel_items[1:], shift=LEFT * 0.3)],
        )

        water = boxes[5]
        q = chip("Water: zero or the letter O?", AMBER, 22).next_to(panel_items, DOWN, buff=0.5)
        check = formula(r"2500+1800+1500+1000=6800\ \checkmark", MINT, 32).next_to(q, DOWN, buff=0.35)
        fix = T("1,000", 26, MINT).move_to(table[3][1])
        self.narrate(
            "But look at the water line. Is that a zero, or the letter O? A blurry printer makes it ambiguous. "
            "Good reasoning uses context: if the water costs one thousand, the items add up to exactly the printed "
            "total. So it's a zero.",
            [water[0].animate.set_stroke(AMBER, 4), Indicate(table[3], color=AMBER)],
            [FadeIn(q, shift=UP * 0.2)],
            [Write(check)],
            [ReplacementTransform(table[3][1], fix)],
        )
        self.wipe(keep=[tag])

        hard = VGroup(chip("tiny fonts", CORAL, 26), chip("handwriting", CORAL, 26), chip("rotated or curved text", CORAL, 26),
                      chip("low resolution", CORAL, 26), chip("dense tables and charts", CORAL, 26)).arrange_in_grid(2, 3, buff=0.35)
        tip = T("Tip: crop to the part you care about, and ask the model to double check numbers.", 24, MUTED)
        tip.next_to(hard, DOWN, buff=0.8)
        self.narrate(
            "Text is still one of the trickiest things for vision models. Tiny fonts, handwriting, rotated text, low "
            "resolution, and dense charts all cause mistakes. A practical tip: crop to the part you care about, and "
            "ask the model to double check any numbers that matter.",
            [LaggedStart(*[FadeIn(h, scale=0.8) for h in hard], lag_ratio=0.15)],
            [],
            [FadeIn(tip, shift=UP * 0.2)],
        )
        self.wipe(1.0)
