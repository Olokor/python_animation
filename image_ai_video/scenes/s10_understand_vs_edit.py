from scenes.common import *


class S10UnderstandVsEdit(BaseScene):
    """The pivot: understanding an image is not the same as editing one."""

    def construct(self):
        a = T("UNDERSTANDING AN IMAGE", 44, CYAN, BOLD)
        neq = T("≠", 90, INK, BOLD)
        b = T("GENERATING OR EDITING ONE", 44, VIOLET, BOLD)
        g = VGroup(a, neq, b).arrange(DOWN, buff=0.35)
        self.narrate(
            "So far, everything has been about understanding: pixels in, words out. But at the start we also saw "
            "AI swapping clothes and adding objects. Here's the thing. Understanding an image and editing an image "
            "are related, but they are not the same task.",
            [FadeIn(a, shift=DOWN * 0.3)],
            [GrowFromCenter(neq)],
            [FadeIn(b, shift=UP * 0.3)],
            [],
        )
        self.play(g.animate.scale(0.5).to_edge(UP, buff=0.4), run_time=0.8)

        h = 1.55
        pa = photo("person_red_shirt.jpg", h, CYAN)
        sa1 = stage("Visual understanding", CYAN, 3.2, 0.8, 22)
        ra = bubble("The person is wearing a red shirt.", CYAN, 3.2, 20)
        rowA = Group(pa, sa1, ra).arrange(RIGHT, buff=0.75).shift(UP * 0.7)
        aA = VGroup(arrow(pa.get_right(), sa1.get_left(), CYAN), arrow(sa1.get_right(), ra.get_left(), CYAN))
        labA = T("A", 30, CYAN, BOLD).next_to(rowA, LEFT, buff=0.4)

        pb = photo("person_red_shirt.jpg", h, VIOLET)
        instr = chip("+ \"make it a black suit\"", AMBER, 18)
        inB = Group(pb, instr).arrange(DOWN, buff=0.15)
        sb1 = stage("Generative model", VIOLET, 3.2, 0.8, 22)
        rb = photo("person_suit.jpg", h, VIOLET)
        rowB = Group(inB, sb1, rb).arrange(RIGHT, buff=0.75).shift(DOWN * 1.9)
        rowB.align_to(rowA, LEFT)
        aB = VGroup(arrow(inB.get_right(), sb1.get_left(), VIOLET), arrow(sb1.get_right(), rb.get_left(), VIOLET))
        labB = T("B", 30, VIOLET, BOLD).next_to(rowB, LEFT, buff=0.4).match_x(labA)

        self.narrate(
            "Workflow A: an image goes into a system that understands it, and text comes out.",
            [FadeIn(labA), FadeIn(pa)],
            [GrowArrow(aA[0]), FadeIn(sa1)],
            [GrowArrow(aA[1]), FadeIn(ra, shift=RIGHT * 0.2)],
        )
        self.narrate(
            "Workflow B: an image plus an instruction goes into a generative model, and a brand new image comes out. "
            "Every pixel of that output has to be created. The system needs understanding to know what to change, "
            "but it also needs the ability to produce realistic pixels. Let's see how that works.",
            [FadeIn(labB), FadeIn(inB)],
            [GrowArrow(aB[0]), FadeIn(sb1)],
            [GrowArrow(aB[1]), FadeIn(rb, shift=RIGHT * 0.2)],
            [pulses(aB, VIOLET)],
            [],
        )
        self.wipe(1.0)
