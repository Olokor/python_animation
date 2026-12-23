"""
Rigged flat characters.

A Person is rebuilt from data (style + pose + mood), and every build has the
same sub-mobject structure, so moving between poses or expressions is a
plain Transform. Usage:

    alex = Person(ALEX_STYLE).move_to_feet(LEFT * 3 + DOWN * 3)
    self.play(alex.to(pose="celebrate", mood="smile"))
"""
import numpy as np
from manim import (
    VGroup, VMobject, Line, Circle, Ellipse, Dot, Polygon, RoundedRectangle,
    ArcBetweenPoints, Rectangle, Transform, Succession, AnimationGroup,
    CapStyleType, LineJointType, DEGREES, ORIGIN, UP, DOWN, LEFT, RIGHT,
    ManimColor, rate_functions, Wait,
)
from .style import (
    ALEX, JORDAN, GOLD, TEXT, INK, SKIN, CREAM, MUTED, STEEL, MONEY_IN,
    ManimColor as _MC,
)

BASE_H = 2.75  # model height in its own units (feet to top of head)

# ---------------------------------------------------------------- styles
ALEX_STYLE = dict(
    skin=SKIN[0], top=ALEX, top_shade=ManimColor("#1F8A94"), pants=ManimColor("#2C3550"),
    shoes=ManimColor("#151B28"), hair="short", hair_color=ManimColor("#14100E"),
    extra="lanyard", glasses=False, collar=TEXT,
)
JORDAN_STYLE = dict(
    skin=SKIN[1], top=JORDAN, top_shade=ManimColor("#6555D8"), pants=ManimColor("#262B40"),
    shoes=ManimColor("#151B28"), hair="bob", hair_color=ManimColor("#24170F"),
    extra="blazer", glasses=True, collar=CREAM,
)
AZER_STYLE = dict(
    skin=SKIN[3], top=ManimColor("#3D4A63"), top_shade=ManimColor("#2E3850"), pants=ManimColor("#2B3247"),
    shoes=ManimColor("#151B28"), hair="hardhat", hair_color=ManimColor("#F2C230"),
    extra="hivis", glasses=False, collar=None,
)
CHUMA_STYLE = dict(
    skin=SKIN[2], top=ManimColor("#2F9E67"), top_shade=ManimColor("#237A4F"), pants=ManimColor("#2A2F44"),
    shoes=ManimColor("#151B28"), hair="short", hair_color=ManimColor("#120E0C"),
    extra="strap", glasses=False, collar=TEXT,
)


def extra_style(accent=STEEL, skin_i=4, hair="short"):
    return dict(
        skin=SKIN[skin_i], top=accent, top_shade=ManimColor(accent).darker(0.3),
        pants=ManimColor("#2A3046"), shoes=ManimColor("#151B28"), hair=hair,
        hair_color=ManimColor("#17110E"), extra=None, glasses=False, collar=None,
    )


# ---------------------------------------------------------------- poses
# Angles in degrees, absolute, 0 = straight down, positive swings toward +x.
# arms: (upper, fore). legs: (thigh, shin).
POSES = {
    "stand":      dict(la=(-8, -4), ra=(8, 4), ll=(-4, -2), rl=(4, 2)),
    "relaxed":    dict(la=(-14, 10), ra=(14, -10), ll=(-5, -3), rl=(5, 3)),
    "celebrate":  dict(la=(-150, -175), ra=(150, 175), ll=(-10, -4), rl=(10, 4)),
    "fistpump":   dict(la=(-12, -4), ra=(140, 185), ll=(-6, -2), rl=(6, 2)),
    "point_r":    dict(la=(-10, -6), ra=(95, 92), ll=(-4, -2), rl=(4, 2)),
    "point_l":    dict(la=(-95, -92), ra=(10, 6), ll=(-4, -2), rl=(4, 2)),
    "present_r":  dict(la=(-10, -6), ra=(60, 110), ll=(-4, -2), rl=(4, 2)),
    "shrug":      dict(la=(-55, -150), ra=(55, 150), ll=(-4, -2), rl=(4, 2)),
    "head_hands": dict(la=(-100, 122), ra=(100, -122), ll=(-4, -2), rl=(4, 2)),
    "phone":      dict(la=(-10, -6), ra=(18, -140), ll=(-4, -2), rl=(4, 2)),
    "type":       dict(la=(-22, 75), ra=(22, -75), ll=(-4, -2), rl=(4, 2)),
    "crossed":    dict(la=(-18, 85), ra=(18, -85), ll=(-6, -3), rl=(6, 3)),
    "wave":       dict(la=(-10, -6), ra=(115, 165), ll=(-4, -2), rl=(4, 2)),
    "think":      dict(la=(-18, 85), ra=(28, -150), ll=(-4, -2), rl=(4, 2)),
    "carry":      dict(la=(-30, 70), ra=(30, -70), ll=(-4, -2), rl=(4, 2)),
    "walk_a":     dict(la=(18, 30), ra=(-18, -6), ll=(-22, -8), rl=(18, 30)),
    "walk_b":     dict(la=(-18, -6), ra=(18, 30), ll=(18, 30), rl=(-22, -8)),
    "run_a":      dict(la=(40, 110), ra=(-40, -10), ll=(-35, -10), rl=(30, 75)),
    "run_b":      dict(la=(-40, -10), ra=(40, 110), ll=(30, 75), rl=(-35, -10)),
    "sit":        dict(la=(-12, 60), ra=(12, -60), ll=(-12, -6), rl=(12, 6)),
}

MOODS = {
    #           mouth curve, mouth w, brow inner lift, brow tilt, eye h, o-mouth
    "neutral":  dict(curve=0.35, mw=0.13, lift=0.0, tilt=0, eye=0.10, o=False),
    "smile":    dict(curve=1.6, mw=0.17, lift=0.02, tilt=0, eye=0.10, o=False),
    "grin":     dict(curve=2.4, mw=0.2, lift=0.03, tilt=0, eye=0.07, o=False),
    "worried":  dict(curve=-0.9, mw=0.13, lift=0.05, tilt=-18, eye=0.10, o=False),
    "sad":      dict(curve=-1.4, mw=0.14, lift=0.05, tilt=-24, eye=0.06, o=False),
    "shocked":  dict(curve=0.1, mw=0.1, lift=0.06, tilt=8, eye=0.13, o=True),
    "thinking": dict(curve=-0.2, mw=0.1, lift=0.03, tilt=12, eye=0.09, o=False),
    "determined": dict(curve=0.4, mw=0.14, lift=-0.02, tilt=16, eye=0.09, o=False),
    "sleep":    dict(curve=0.5, mw=0.1, lift=0.0, tilt=0, eye=0.012, o=False),
    "calm":     dict(curve=0.9, mw=0.14, lift=0.0, tilt=0, eye=0.05, o=False),
}

SH_Y, SH_X = 1.93, 0.33
HIP_Y, HIP_X = 1.05, 0.16
UPPER, FORE = 0.5, 0.46
THIGH, SHIN = 0.55, 0.5
HEAD_C = np.array([0, 2.42, 0])
HEAD_R = 0.31


def _dir(a_deg):
    a = a_deg * DEGREES
    return np.array([np.sin(a), -np.cos(a), 0.0])


def _limb(p0, a1, l1, a2, l2):
    p1 = p0 + _dir(a1) * l1
    p2 = p1 + _dir(a2) * l2
    return p0, p1, p2


def _seg(p, q, color, w):
    ln = Line(p, q, stroke_color=color, stroke_width=w)
    ln.set_cap_style(CapStyleType.ROUND)
    return ln


def _poly(points, color, stroke=0, stroke_color=None, opacity=1.0):
    p = Polygon(*points, fill_color=color, fill_opacity=opacity,
                stroke_width=stroke, stroke_color=stroke_color or color)
    return p


def _arc_pts(c, r, a0, a1, n=24, sx=1.0, sy=1.0):
    ts = np.linspace(a0, a1, n)
    return [c + np.array([np.cos(t) * r * sx, np.sin(t) * r * sy, 0]) for t in ts]


class Person(VGroup):
    def __init__(self, style, pose="stand", mood="neutral", look=0.0, size=2.6,
                 droop=0.0, tilt=0.0, **kwargs):
        super().__init__(**kwargs)
        self.style = dict(style)
        self.pose_name = pose
        self.mood_name = mood
        self.look = look
        self.size = size
        self.droop = droop
        self.tilt = tilt
        self._build()
        k = size / BASE_H
        self.scale(k, about_point=ORIGIN)
        if tilt:
            self.rotate(tilt * DEGREES, about_point=ORIGIN)

    # ---------------------------------------------------------- building
    def _build(self):
        s = self.style
        P = POSES[self.pose_name] if isinstance(self.pose_name, str) else self.pose_name
        M = MOODS[self.mood_name]
        k = self.size / BASE_H
        limb_w = 17 * k / 0.95
        arm_w = 14 * k / 0.95

        anchor = Dot(ORIGIN, radius=0.001, fill_opacity=0, stroke_width=0)
        top_ref = Dot(HEAD_C + UP * (HEAD_R + 0.05), radius=0.001, fill_opacity=0, stroke_width=0)

        # legs
        hl, hr = np.array([-HIP_X, HIP_Y, 0]), np.array([HIP_X, HIP_Y, 0])
        l0, l1, l2 = _limb(hl, P["ll"][0], THIGH, P["ll"][1], SHIN)
        r0, r1, r2 = _limb(hr, P["rl"][0], THIGH, P["rl"][1], SHIN)
        legs = VGroup(
            _seg(l0, l1, s["pants"], limb_w), _seg(l1, l2, s["pants"], limb_w),
            _seg(r0, r1, s["pants"], limb_w), _seg(r1, r2, s["pants"], limb_w),
        )
        shoes = VGroup(
            Ellipse(width=0.26, height=0.12, fill_color=s["shoes"], fill_opacity=1, stroke_width=0).move_to(l2 + LEFT * 0.04 + DOWN * 0.02),
            Ellipse(width=0.26, height=0.12, fill_color=s["shoes"], fill_opacity=1, stroke_width=0).move_to(r2 + RIGHT * 0.04 + DOWN * 0.02),
        )

        # torso
        torso = RoundedRectangle(corner_radius=0.2, width=0.78, height=1.08,
                                 fill_color=s["top"], fill_opacity=1, stroke_width=0)
        torso.move_to([0, 1.5, 0])
        belt = Rectangle(width=0.7, height=0.08, fill_color=s["pants"], fill_opacity=1, stroke_width=0).move_to([0, 1.0, 0])

        # torso extras (always the same structure for a given style)
        extra = VGroup()
        e = s.get("extra")
        if e == "lanyard":
            extra.add(
                _seg([-0.12, 1.98, 0], [0, 1.6, 0], CREAM, 3 * k / 0.95),
                _seg([0.12, 1.98, 0], [0, 1.6, 0], CREAM, 3 * k / 0.95),
                RoundedRectangle(corner_radius=0.02, width=0.15, height=0.19, fill_color=TEXT,
                                 fill_opacity=1, stroke_width=0).move_to([0, 1.5, 0]),
                Rectangle(width=0.1, height=0.03, fill_color=ALEX, fill_opacity=1, stroke_width=0).move_to([0, 1.53, 0]),
            )
        elif e == "blazer":
            extra.add(
                _poly([[-0.06, 2.02, 0], [0.06, 2.02, 0], [0.1, 1.2, 0], [-0.1, 1.2, 0]], s["collar"]),
                _poly([[-0.07, 2.02, 0], [-0.26, 1.98, 0], [-0.1, 1.45, 0]], s["top_shade"]),
                _poly([[0.07, 2.02, 0], [0.26, 1.98, 0], [0.1, 1.45, 0]], s["top_shade"]),
                Dot([0.0, 1.32, 0], radius=0.025, color=GOLD),
            )
        elif e == "hivis":
            vest = ManimColor("#F28C28")
            extra.add(
                _poly([[-0.39, 1.98, 0], [-0.08, 1.98, 0], [-0.08, 1.02, 0], [-0.39, 1.02, 0]], vest),
                _poly([[0.39, 1.98, 0], [0.08, 1.98, 0], [0.08, 1.02, 0], [0.39, 1.02, 0]], vest),
                Rectangle(width=0.78, height=0.06, fill_color=ManimColor("#E8EEF5"), fill_opacity=1, stroke_width=0).move_to([0, 1.35, 0]),
                Rectangle(width=0.78, height=0.06, fill_color=ManimColor("#E8EEF5"), fill_opacity=1, stroke_width=0).move_to([0, 1.18, 0]),
            )
        elif e == "strap":
            extra.add(
                _seg([-0.3, 1.98, 0], [0.32, 1.12, 0], ManimColor("#3B2A20"), 6 * k / 0.95),
                _poly([[-0.07, 2.02, 0], [0.07, 2.02, 0], [0, 1.88, 0]], s["collar"]),
            )
        else:
            extra.add(_poly([[-0.09, 2.02, 0], [0.09, 2.02, 0], [0, 1.9, 0]], s["top_shade"]))

        # arms
        shl, shr = np.array([-SH_X, SH_Y, 0]), np.array([SH_X, SH_Y, 0])
        a0, a1, a2 = _limb(shl, P["la"][0], UPPER, P["la"][1], FORE)
        b0, b1, b2 = _limb(shr, P["ra"][0], UPPER, P["ra"][1], FORE)
        arms = VGroup(
            _seg(a0, a1, s["top_shade"], arm_w), _seg(a1, a2, s["top_shade"], arm_w),
            _seg(b0, b1, s["top_shade"], arm_w), _seg(b1, b2, s["top_shade"], arm_w),
        )
        hands = VGroup(
            Circle(radius=0.075, fill_color=s["skin"], fill_opacity=1, stroke_width=0).move_to(a2),
            Circle(radius=0.075, fill_color=s["skin"], fill_opacity=1, stroke_width=0).move_to(b2),
        )

        # head
        hc = HEAD_C + DOWN * self.droop
        neck = Rectangle(width=0.16, height=0.18, fill_color=s["skin"], fill_opacity=1, stroke_width=0).move_to([0, 2.05 - self.droop * 0.5, 0])
        head = Circle(radius=HEAD_R, fill_color=s["skin"], fill_opacity=1, stroke_width=0).move_to(hc)
        ears = VGroup(
            Circle(radius=0.06, fill_color=s["skin"], fill_opacity=1, stroke_width=0).move_to(hc + LEFT * 0.3),
            Circle(radius=0.06, fill_color=s["skin"], fill_opacity=1, stroke_width=0).move_to(hc + RIGHT * 0.3),
        )
        hair = self._hair(hc)

        # face
        lk = self.look * 0.07
        fc = hc + RIGHT * lk
        eh = M["eye"]
        eyes = VGroup(
            Ellipse(width=0.075, height=eh, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(fc + np.array([-0.11, 0.03, 0])),
            Ellipse(width=0.075, height=eh, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(fc + np.array([0.11, 0.03, 0])),
        )
        by = 0.14
        lift, tilt = M["lift"], M["tilt"] * DEGREES
        bl_c = fc + np.array([-0.11, by + lift, 0])
        br_c = fc + np.array([0.11, by + lift, 0])
        half = 0.065
        # tilt>0 means inner ends down (determined), tilt<0 inner ends up (worried)
        bl = _seg(bl_c + np.array([-half, -np.sin(tilt) * half, 0]), bl_c + np.array([half, np.sin(tilt) * half, 0]) + DOWN * 0, INK, 3.2 * k / 0.95)
        br = _seg(br_c + np.array([-half, np.sin(tilt) * half, 0]), br_c + np.array([half, -np.sin(tilt) * half, 0]), INK, 3.2 * k / 0.95)
        brows = VGroup(bl, br)
        my = fc + DOWN * 0.13
        mw = M["mw"]
        curve = M["curve"] if abs(M["curve"]) > 0.02 else 0.02
        mouth = ArcBetweenPoints(my + LEFT * mw / 2, my + RIGHT * mw / 2, angle=curve,
                                 stroke_color=INK, stroke_width=3.2 * k / 0.95)
        mouth.set_cap_style(CapStyleType.ROUND)
        omouth = Ellipse(width=0.07, height=0.09, fill_color=INK, fill_opacity=1 if M["o"] else 0,
                         stroke_width=0).move_to(my + DOWN * 0.01)
        if M["o"]:
            mouth.set_stroke(opacity=0)
        glasses = VGroup()
        if s.get("glasses"):
            gl = Circle(radius=0.075, stroke_color=INK, stroke_width=2.6 * k / 0.95).move_to(eyes[0])
            gr = Circle(radius=0.075, stroke_color=INK, stroke_width=2.6 * k / 0.95).move_to(eyes[1])
            br_ = _seg(gl.get_right(), gr.get_left(), INK, 2.6 * k / 0.95)
            glasses.add(gl, gr, br_)
        face = VGroup(eyes, brows, mouth, omouth, glasses)

        if s.get("faceless"):
            face.set_opacity(0)
        self.add(anchor, top_ref, legs, shoes, belt, torso, extra, neck, arms, hands, ears, head, hair, face)
        self.parts = dict(legs=legs, arms=arms, hands=hands, head=head, face=face, eyes=eyes,
                          torso=torso, hair=hair, mouth=mouth)

    def _hair(self, hc):
        s = self.style
        c = s["hair_color"]
        h = s["hair"]
        g = VGroup()
        if h == "short":
            pts = _arc_pts(hc, HEAD_R + 0.025, 0.05, np.pi - 0.05, 26)
            pts += [hc + np.array([-0.22, 0.13, 0]), hc + np.array([0.0, 0.17, 0]), hc + np.array([0.24, 0.12, 0])]
            g.add(_poly(pts, c))
        elif h == "bob":
            outer = _arc_pts(hc, HEAD_R + 0.06, -0.55, np.pi + 0.55, 30)
            inner = [hc + np.array([-0.27, -0.12, 0]), hc + np.array([-0.2, 0.12, 0]),
                     hc + np.array([0.05, 0.17, 0]), hc + np.array([0.22, 0.1, 0]), hc + np.array([0.27, -0.12, 0])]
            g.add(_poly(outer + inner, c))
            g.add(Circle(radius=0.1, fill_color=c, fill_opacity=1, stroke_width=0).move_to(hc + UP * 0.36))
        elif h == "hardhat":
            dome = _arc_pts(hc + UP * 0.08, HEAD_R + 0.04, 0, np.pi, 24)
            g.add(_poly(dome, c))
            g.add(RoundedRectangle(corner_radius=0.03, width=0.78, height=0.07, fill_color=c, fill_opacity=1, stroke_width=0).move_to(hc + UP * 0.1))
        elif h == "curly":
            for i, a in enumerate(np.linspace(0.15, np.pi - 0.15, 7)):
                g.add(Circle(radius=0.1, fill_color=c, fill_opacity=1, stroke_width=0).move_to(
                    hc + np.array([np.cos(a) * 0.29, np.sin(a) * 0.29, 0])))
        else:  # bald / none
            g.add(Dot(hc, radius=0.001, fill_opacity=0))
        return g

    # ---------------------------------------------------------- helpers
    def feet(self):
        return self[0].get_center()

    def top(self):
        return self[1].get_center()

    def head_point(self):
        return self.parts["head"].get_center()

    def move_to_feet(self, point):
        self.shift(np.array(point) - self.feet())
        return self

    def posed(self, pose=None, mood=None, look=None, droop=None, tilt=None, shift=ORIGIN):
        p = Person(self.style,
                   pose=self.pose_name if pose is None else pose,
                   mood=self.mood_name if mood is None else mood,
                   look=self.look if look is None else look,
                   size=self.size,
                   droop=self.droop if droop is None else droop,
                   tilt=self.tilt if tilt is None else tilt)
        p.move_to_feet(self.feet() + np.array(shift))
        return p

    def to(self, run_time=0.6, **kw):
        """Transform to a new pose/mood. Updates this person's state."""
        target = self.posed(**kw)
        self.pose_name, self.mood_name = target.pose_name, target.mood_name
        self.look, self.droop, self.tilt = target.look, target.droop, target.tilt
        return Transform(self, target, run_time=run_time, rate_func=rate_functions.smooth)

    def blink(self):
        eyes = self.parts["eyes"]
        return Succession(
            eyes.animate(run_time=0.07).stretch(0.12, 1),
            eyes.animate(run_time=0.09).stretch(1 / 0.12, 1),
        )

    def _cycle(self, dx, steps, step_time, a, b, end_pose):
        feet0 = self.feet().copy()
        per = dx / steps
        anims = []
        for i in range(steps):
            tgt = self.posed(pose=a if i % 2 == 0 else b)
            tgt.move_to_feet(feet0 + RIGHT * per * (i + 1))
            anims.append(Transform(self, tgt, run_time=step_time, rate_func=rate_functions.linear))
        end = self.posed(pose=end_pose)
        end.move_to_feet(feet0 + RIGHT * dx)
        anims.append(Transform(self, end, run_time=0.2))
        self.pose_name = end_pose
        return Succession(*anims)

    def walk(self, dx, steps=4, step_time=0.32, end_pose="stand"):
        """Walk cycle: alternate leg poses while moving dx along x."""
        return self._cycle(dx, steps, step_time, "walk_a", "walk_b", end_pose)

    def run(self, dx, steps=6, step_time=0.18, end_pose="stand"):
        return self._cycle(dx, steps, step_time, "run_a", "run_b", end_pose)


def alex(**kw):
    return Person(ALEX_STYLE, **kw)


def jordan(**kw):
    return Person(JORDAN_STYLE, **kw)


def azer(**kw):
    return Person(AZER_STYLE, **kw)


def chuma(**kw):
    return Person(CHUMA_STYLE, **kw)


def silhouette(color=STEEL, size=2.2, accent=None, pose="stand"):
    """Flat grey extra, used for crowds, customers, tenants, staff."""
    st = extra_style(accent or ManimColor("#4A556E"))
    st["skin"] = ManimColor("#5E6982")
    st["hair_color"] = ManimColor("#3A4358")
    st["pants"] = ManimColor("#38415A")
    st["faceless"] = True
    return Person(st, pose=pose, mood="neutral", size=size)
