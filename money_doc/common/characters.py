"""The recurring cast, built from primitives so every character shares one design language.

A Character is a VGroup with named parts (legs, body, arms, head, eyes, mouth,
accessory). Helper methods return ready-to-play animations: walking, nodding,
pointing, mood changes.
"""

from __future__ import annotations

import numpy as np
from manim import (
    Arc, Circle, Dot, Ellipse, Line, Polygon, Rectangle, RoundedRectangle,
    Triangle, VGroup, UpdateFromAlphaFunc, Rotate, Succession, AnimationGroup,
    Transform, PI, UP, DOWN, LEFT, RIGHT, ORIGIN, there_and_back, smooth, linear,
)

from .style import (
    BLUE, BLUE_DK, GOLD, GREEN, RED, TEAL, ORANGE, WHITE, GREY, WOOD, SAND,
    SKIN, BG, BG2, PAPER, LEAF, ManimColor,
)

INK = ManimColor("#1A1A2E")


class Character(VGroup):
    """A simple expressive figure ~2.4 units tall at scale 1."""

    def __init__(self, body_color=BLUE, skin=SKIN[1], accessory=None, **kwargs):
        super().__init__(**kwargs)
        self.body_color = body_color
        self.skin = skin

        self.leg_l = Line([-0.18, -0.55, 0], [-0.22, -1.2, 0], stroke_width=10, color=INK)
        self.leg_r = Line([0.18, -0.55, 0], [0.22, -1.2, 0], stroke_width=10, color=INK)
        self.body = RoundedRectangle(width=0.8, height=1.0, corner_radius=0.28,
                                     fill_color=body_color, fill_opacity=1, stroke_width=0)
        self.body.move_to([0, -0.1, 0])
        self.arm_l = Line([-0.38, 0.25, 0], [-0.62, -0.38, 0], stroke_width=9, color=body_color)
        self.arm_r = Line([0.38, 0.25, 0], [0.62, -0.38, 0], stroke_width=9, color=body_color)
        self.hand_l = Dot(self.arm_l.get_end(), radius=0.08, color=skin)
        self.hand_r = Dot(self.arm_r.get_end(), radius=0.08, color=skin)
        self.head = Circle(radius=0.38, fill_color=skin, fill_opacity=1, stroke_width=0).move_to([0, 0.78, 0])
        self.eye_l = Dot([-0.13, 0.84, 0], radius=0.045, color=INK)
        self.eye_r = Dot([0.13, 0.84, 0], radius=0.045, color=INK)
        self.mouth = self._mouth("smile")

        self.add(self.leg_l, self.leg_r, self.body, self.arm_l, self.arm_r,
                 self.hand_l, self.hand_r, self.head, self.eye_l, self.eye_r, self.mouth)
        self.accessory = VGroup()
        if accessory is not None:
            self.accessory = accessory(self)
            self.add(self.accessory)

    # -- face ---------------------------------------------------------------
    def _mouth(self, mood: str):
        c = self.head.get_center() + DOWN * 0.16
        if mood == "smile":
            m = Arc(radius=0.16, start_angle=PI + 0.45, angle=PI - 0.9, color=INK, stroke_width=5)
        elif mood == "worried":
            m = Arc(radius=0.16, start_angle=0.45, angle=PI - 0.9, color=INK, stroke_width=5)
            c = c + DOWN * 0.08
        elif mood == "shock":
            m = Circle(radius=0.07, color=INK, stroke_width=5)
        else:
            m = Line(LEFT * 0.12, RIGHT * 0.12, color=INK, stroke_width=5)
        return m.move_to(c)

    def mood(self, mood: str):
        """Animation: switch facial expression."""
        target = self._mouth(mood).scale(self.head.width / 0.76)
        target.move_to(self.head.get_center() + DOWN * (0.16 + (0.08 if mood == "worried" else 0)) * self.head.width / 0.76)
        return Transform(self.mouth, target)

    # -- motion -------------------------------------------------------------
    def walk_to(self, point, run_time=2.0, steps=None):
        """Animation: walk with a small bob and swinging legs."""
        start = self.get_center().copy()
        target = np.array(point, dtype=float)
        delta = target - start
        steps = steps or max(2, int(np.linalg.norm(delta) * 1.6))
        legs = (self.leg_l.copy(), self.leg_r.copy())
        hip = self.body.get_bottom()
        scale = self.head.width / 0.76

        def update(mob, a):
            pos = start + delta * a  # constant walking speed
            bob = abs(np.sin(a * steps * PI)) * 0.06 * scale
            mob.move_to(pos + UP * bob)
            swing = np.sin(a * steps * PI) * 0.35
            hip_now = mob.body.get_bottom()
            for leg, base, sign in ((mob.leg_l, legs[0], 1), (mob.leg_r, legs[1], -1)):
                leg.become(base.copy().shift(hip_now - hip).rotate(sign * swing, about_point=hip_now))

        return UpdateFromAlphaFunc(self, update, run_time=run_time, rate_func=linear)

    def nod(self, times=1, run_time=0.8):
        face = VGroup(self.head, self.eye_l, self.eye_r, self.mouth, self.accessory)
        return Succession(*[face.animate(rate_func=there_and_back, run_time=run_time / times)
                            .shift(DOWN * 0.08 * self.head.width / 0.76) for _ in range(times)])

    def raise_arm(self, side="r", angle=1.9, run_time=0.6):
        arm, hand = (self.arm_r, self.hand_r) if side == "r" else (self.arm_l, self.hand_l)
        a = -angle if side == "l" else angle
        return AnimationGroup(Rotate(VGroup(arm, hand), angle=a, about_point=arm.get_start()),
                              run_time=run_time)

    def hand_point(self, side="r"):
        return (self.hand_r if side == "r" else self.hand_l).get_center()


# ---------------------------------------------------------------- accessories
def straw_hat(c):
    top = c.head.get_top()
    brim = Ellipse(width=1.05, height=0.18, fill_color=SAND, fill_opacity=1, stroke_width=0).move_to(top + DOWN * 0.08)
    crown = RoundedRectangle(width=0.52, height=0.28, corner_radius=0.1, fill_color=SAND,
                             fill_opacity=1, stroke_width=0).move_to(top + UP * 0.06)
    band = Rectangle(width=0.52, height=0.06, fill_color=RED, fill_opacity=1, stroke_width=0).move_to(top + DOWN * 0.02)
    return VGroup(brim, crown, band)


def cap(c):
    top = c.head.get_top()
    dome = Arc(radius=0.38, start_angle=0, angle=PI, fill_color=BLUE_DK, fill_opacity=1, stroke_width=0).move_to(top + DOWN * 0.1)
    bill = Ellipse(width=0.5, height=0.1, fill_color=BLUE_DK, fill_opacity=1, stroke_width=0).move_to(top + DOWN * 0.2 + RIGHT * 0.3)
    return VGroup(dome, bill)


def apron(c):
    a = RoundedRectangle(width=0.5, height=0.7, corner_radius=0.08, fill_color=WHITE, fill_opacity=1, stroke_width=0)
    return VGroup(a.move_to(c.body.get_center() + DOWN * 0.1))


def leather_apron(c):
    a = RoundedRectangle(width=0.55, height=0.72, corner_radius=0.08, fill_color=WOOD, fill_opacity=1, stroke_width=0)
    mono = Circle(radius=0.08, color=GOLD, stroke_width=3).move_to(c.eye_r.get_center())
    chain = Line(mono.get_bottom(), mono.get_bottom() + DOWN * 0.3 + RIGHT * 0.1, color=GOLD, stroke_width=1.5)
    return VGroup(a.move_to(c.body.get_center() + DOWN * 0.1), mono, chain)


def sash(color):
    def make(c):
        s = Line(c.body.get_corner(UP + LEFT) + RIGHT * 0.1, c.body.get_corner(DOWN + RIGHT) + LEFT * 0.1,
                 color=color, stroke_width=12)
        return VGroup(s)
    return make


def necklace(color=WHITE):
    def make(c):
        base = c.body.get_top() + DOWN * 0.08
        return VGroup(*[Dot(base + np.array([0.28 * np.cos(a), 0.14 * np.sin(a) - 0.1, 0]), radius=0.04, color=color)
                        for a in np.linspace(PI + 0.4, 2 * PI - 0.4, 7)])
    return make


def round_hat(c):
    top = c.head.get_top()
    brim = Ellipse(width=0.95, height=0.14, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(top + DOWN * 0.04)
    dome = Arc(radius=0.22, start_angle=0, angle=PI, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(top + UP * 0.06)
    return VGroup(brim, dome)


def headset(c):
    band = Arc(radius=0.42, start_angle=0.2, angle=PI - 0.4, color=GREY, stroke_width=5).move_to(c.head.get_center() + UP * 0.12)
    mic = Line(c.head.get_left() + DOWN * 0.05, c.head.get_center() + DOWN * 0.22 + LEFT * 0.12, color=GREY, stroke_width=4)
    return VGroup(band, mic)


def tie(color=RED):
    def make(c):
        t = Polygon([0, 0, 0], [0.08, -0.1, 0], [0, -0.45, 0], [-0.08, -0.1, 0],
                    fill_color=color, fill_opacity=1, stroke_width=0)
        return VGroup(t.move_to(c.body.get_top() + DOWN * 0.3))
    return make


def scarf(color=GREEN):
    def make(c):
        s = RoundedRectangle(width=0.7, height=0.16, corner_radius=0.07, fill_color=color, fill_opacity=1, stroke_width=0)
        tail = Rectangle(width=0.14, height=0.35, fill_color=color, fill_opacity=1, stroke_width=0)
        s.move_to(c.body.get_top() + DOWN * 0.04)
        tail.next_to(s, DOWN, buff=0).shift(RIGHT * 0.15)
        return VGroup(s, tail)
    return make


def collar(color=WHITE):
    def make(c):
        top = c.body.get_top()
        return VGroup(Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(0.1).rotate(PI).move_to(top + DOWN * 0.08 + LEFT * 0.1),
                      Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(0.1).rotate(PI).move_to(top + DOWN * 0.08 + RIGHT * 0.1))
    return make


def combine(*fns):
    def make(c):
        return VGroup(*[f(c) for f in fns])
    return make


# ---------------------------------------------------------------- the cast
def maya(scale=1.0):
    return Character(BLUE, SKIN[0], combine(collar(), necklace(GOLD))).scale(scale)


def farmer(scale=1.0):
    return Character(LEAF, SKIN[1], straw_hat).scale(scale)


def fisher(scale=1.0):
    return Character(TEAL, SKIN[3], cap).scale(scale)


def baker(scale=1.0):
    return Character(ORANGE, SKIN[2], apron).scale(scale)


def scribe(scale=1.0):
    return Character(ManimColor("#7B5EA7"), SKIN[1], sash(GOLD)).scale(scale)


def tama(scale=1.0):
    return Character(ManimColor("#1F7A73"), SKIN[3], sash(TEAL)).scale(scale)


def leto(scale=1.0):
    return Character(ManimColor("#B35C1E"), SKIN[0], necklace(WHITE)).scale(scale)


def song_merchant(scale=1.0):
    return Character(ManimColor("#8E2F3C"), SKIN[4], round_hat).scale(scale)


def goldsmith(scale=1.0):
    return Character(ManimColor("#4A4E69"), SKIN[2], leather_apron).scale(scale)


def london_merchant(scale=1.0):
    return Character(ManimColor("#2F3E46"), SKIN[4], round_hat).scale(scale)


def banker(scale=1.0):
    return Character(BLUE_DK, SKIN[2], combine(headset, tie(BLUE))).scale(scale)


def sam(scale=1.0):
    return Character(ManimColor("#2E6F57"), SKIN[2], scarf(GREEN)).scale(scale)


def dev(scale=1.0):
    return Character(ManimColor("#5A2A35"), SKIN[3], tie(RED)).scale(scale)


def villager(color, skin_i=0, scale=1.0):
    return Character(color, SKIN[skin_i % len(SKIN)]).scale(scale)


def silhouette(scale=1.0, color=GREY):
    c = Character(color, color).scale(scale)
    for part in (c.eye_l, c.eye_r, c.mouth):
        part.set_opacity(0)
    return c
