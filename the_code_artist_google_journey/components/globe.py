"""A lightweight 3D globe: wireframe graticule plus dotted continents.

Continents come from a coarse hand-made land mask (10 degree bands), drawn as
dots. It's stylised on purpose: readable, original, fast to render in Cairo.
"""

from __future__ import annotations

import numpy as np
from manim import ArcBetweenPoints, Dot, ParametricFunction, VGroup, VMobject

import theme as T

# latitude band -> list of (lon_start, lon_end) land spans
LAND = {
    75: [(-125, -75), (-55, -20), (55, 140)],
    65: [(-165, -60), (-50, -25), (10, 30), (30, 180)],
    55: [(-165, -60), (-8, 0), (5, 40), (40, 160)],
    45: [(-125, -65), (-5, 40), (40, 140)],
    35: [(-120, -78), (-10, 10), (10, 42), (45, 140)],
    25: [(-110, -80), (-15, 55), (68, 120)],
    15: [(-100, -85), (-17, 50), (74, 82), (98, 110)],
    5: [(-78, -50), (-10, 45), (96, 122)],
    -5: [(-80, -35), (10, 40), (105, 150)],
    -15: [(-76, -40), (12, 40), (125, 145)],
    -25: [(-70, -45), (15, 35), (114, 152)],
    -35: [(-72, -56), (18, 26), (116, 150)],
    -45: [(-75, -65), (166, 176)],
    -55: [(-72, -66)],
}


def latlon_to_xyz(lat: float, lon: float, r: float) -> np.ndarray:
    la, lo = np.radians(lat), np.radians(lon)
    return np.array([r * np.cos(la) * np.cos(lo), r * np.cos(la) * np.sin(lo), r * np.sin(la)])


class Globe(VGroup):
    def __init__(self, radius: float = 2.6, color=T.BLUE, land_color=T.CYAN, **kw):
        super().__init__(**kw)
        self.radius = radius
        self.grid_lines = VGroup()
        for lat in range(-60, 61, 30):
            self.grid_lines.add(ParametricFunction(
                lambda t, la=lat: latlon_to_xyz(la, t, radius), t_range=[-180, 180, 6],
                stroke_color=color, stroke_width=1.2, stroke_opacity=0.35))
        for lon in range(-180, 180, 30):
            self.grid_lines.add(ParametricFunction(
                lambda t, lo=lon: latlon_to_xyz(t, lo, radius), t_range=[-90, 90, 6],
                stroke_color=color, stroke_width=1.2, stroke_opacity=0.35))
        self.land = VGroup()
        for lat_band, spans in LAND.items():
            for dlat in (-2.5, 2.5):
                lat = lat_band + dlat
                for a, b in spans:
                    for lon in np.arange(a, b + 0.1, 5):
                        p = latlon_to_xyz(lat, lon, radius * 1.005)
                        self.land.add(Dot(p, radius=0.028, color=land_color, fill_opacity=0.85))
        self.add(self.grid_lines, self.land)

    def point(self, lat: float, lon: float, lift: float = 1.01) -> np.ndarray:
        return latlon_to_xyz(lat, lon, self.radius * lift) + self.get_center()

    def arc(self, a, b, color=T.CYAN, height: float = 0.35, width: float = 3) -> VMobject:
        """Great-circle style arc lifted off the surface between (lat, lon) pairs."""
        pa, pb = np.array(a, float), np.array(b, float)
        pts = []
        for t in np.linspace(0, 1, 40):
            lat = pa[0] + (pb[0] - pa[0]) * t
            lon = pa[1] + (pb[1] - pa[1]) * t
            lift = 1 + height * np.sin(np.pi * t)
            pts.append(self.point(lat, lon, lift))
        m = VMobject(stroke_color=color, stroke_width=width)
        m.set_points_smoothly(pts)
        return m
