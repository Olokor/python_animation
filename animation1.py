from manim import *

# Vertical 9:16 format for TikTok / Shorts
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16


class HousePrice(Scene):
    def construct(self):
        title = Text("How does ML predict prices?", font_size=36)
        title.to_edge(UP)
        self.play(Write(title))

        axes = Axes(
            x_range=[0, 160, 40],
            y_range=[0, 40, 10],
            x_length=7,
            y_length=7,
            tips=False,
        )
        x_label = Text("Size (m2)", font_size=24).next_to(axes, DOWN)
        y_label = Text("Price (millions)", font_size=24).next_to(axes.y_axis, UP)
        self.play(Create(axes), Write(x_label), Write(y_label))

        data = [(40, 9), (70, 15), (100, 19), (130, 27), (150, 30)]
        dots = VGroup(*[Dot(axes.c2p(x, y), color=YELLOW) for x, y in data])
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.3))

        # The "model" starts wrong, then learns
        line = axes.plot(lambda x: 0.05 * x, x_range=[0, 160], color=RED)
        best = axes.plot(lambda x: 0.2 * x, x_range=[0, 160], color=BLUE)
        self.play(Create(line))
        self.wait(0.5)
        self.play(Transform(line, best), run_time=2)

        # Prediction
        new_dot = Dot(axes.c2p(120, 24), color=GREEN, radius=0.12)
        label = Text("120 m2 -> about 24 million", font_size=28, color=GREEN)
        label.next_to(axes, DOWN, buff=1.2)
        self.play(FadeIn(new_dot, scale=2), Write(label))
        self.wait(2)