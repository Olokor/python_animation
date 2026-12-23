"""Server components: ServerRack and DataCenter."""

from __future__ import annotations

from manim import DOWN, LEFT, RIGHT, UP, Dot, Line, Polygon, RoundedRectangle, VGroup

import theme as T
from components.core import text


class ServerRack(VGroup):
    """A front-on rack with server units and status LEDs. `leds` is a flat VGroup."""

    def __init__(self, units: int = 6, color=T.BLUE, width: float = 1.2, unit_h: float = 0.26,
                 label: str = "", **kw):
        super().__init__(**kw)
        self.units = VGroup()
        self.leds = VGroup()
        for i in range(units):
            u = RoundedRectangle(corner_radius=0.03, width=width - 0.2, height=unit_h, stroke_color=color,
                                 stroke_width=1.2, fill_color=T.BG_PANEL_2, fill_opacity=1)
            vent = VGroup(*[Line(LEFT * 0.12, RIGHT * 0.12, stroke_color=T.DIM, stroke_width=1) for _ in range(2)])
            vent.arrange(DOWN, buff=unit_h * 0.18).move_to(u).align_to(u, LEFT).shift(RIGHT * 0.1)
            led = Dot(radius=unit_h * 0.13, color=T.GREEN if i % 3 else T.CYAN)
            led.move_to(u).align_to(u, RIGHT).shift(LEFT * 0.1)
            self.units.add(VGroup(u, vent, led))
            self.leds.add(led)
        self.units.arrange(DOWN, buff=0.05)
        self.shell = RoundedRectangle(corner_radius=0.08, width=width, height=self.units.height + 0.22,
                                      stroke_color=color, stroke_width=2.2, fill_color=T.BG_PANEL, fill_opacity=1)
        self.units.move_to(self.shell)
        self.add(self.shell, self.units)
        self.label = VGroup()
        if label:
            self.label = text(label, T.TINY, color=T.MUTED).next_to(self.shell, DOWN, buff=0.12)
            self.add(self.label)


class DataCenter(VGroup):
    """Rows of racks receding toward a vanishing point, with a floor plane.

    Depth is faked with scale and dimming, which reads clearly and renders fast.
    `rows` is a list of VGroups, front row first.
    """

    def __init__(self, n_rows: int = 4, racks_per_row: int = 7, color=T.BLUE, **kw):
        super().__init__(**kw)
        self.rows = []
        floor = Polygon([-9, -3.6, 0], [9, -3.6, 0], [3.2, 0.9, 0], [-3.2, 0.9, 0],
                        stroke_width=0, fill_color=T.BG_PANEL, fill_opacity=0.6)
        lanes = VGroup(*[
            Line([x, -3.6, 0], [x * 0.36, 0.9, 0], stroke_color=T.GRID, stroke_width=1.5, stroke_opacity=0.8)
            for x in (-6, -2, 2, 6)
        ])
        self.floor = VGroup(floor, lanes)
        self.add(self.floor)
        for r in range(n_rows - 1, -1, -1):  # draw back rows first
            s = 1.0 * (0.62 ** r)
            row = VGroup(*[ServerRack(units=7, color=color) for _ in range(racks_per_row)])
            row.arrange(RIGHT, buff=0.25).scale(s)
            row.move_to([0, -1.2 + r * 1.05 + (1 - s) * 0.6, 0])
            row.set_opacity(1 - 0.18 * r)
            self.rows.insert(0, row)
            self.add(row)

    def all_leds(self):
        g = VGroup()
        for row in self.rows:
            for rack in row:
                g.add(*rack.leds)
        return g
