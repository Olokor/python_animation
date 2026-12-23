"""Vector-built recurring characters with simple rigging (arms, legs, face)."""
import numpy as np
from manim import *

from config import *

L_, R_ = -1, 1
SKINS = ["#E9BE96", "#D9A77C", "#F1CFAE", "#B9835A", "#8E5E3C", "#E3B48C"]


def capsule(p1, p2, w, color, stroke=None, sw=0):
    p1, p2 = np.array(p1, dtype=float), np.array(p2, dtype=float)
    d = p2 - p1
    r = RoundedRectangle(width=w, height=np.linalg.norm(d) + w, corner_radius=w * 0.49,
                         fill_color=color, fill_opacity=1,
                         stroke_color=stroke or color, stroke_width=sw)
    r.rotate(angle_of_vector(d) - PI / 2)
    r.move_to((p1 + p2) / 2)
    return r


class Person(VGroup):
    """Front-facing cartoon figure. Feet at y=0, about 2.8 units tall before scaling."""

    def __init__(self, skin=SKINS[0], hair="#1C1C1E", top="#2F6FB3", legs="#22262C",
                 shoes="#101214", hair_style="short", glasses=False, jacket=False, coat=False,
                 tie=None, headset=False, hoodie=False, beard=False, rim="#5A626C", scale=1.0):
        super().__init__()
        self.skin = skin
        arm_col = "#F4F5F6" if coat else top
        # legs
        self.leg_l = VGroup(capsule([-0.15, 1.08, 0], [-0.17, 0.12, 0], 0.24, legs),
                            RoundedRectangle(width=0.34, height=0.13, corner_radius=0.06,
                                             fill_color=shoes, fill_opacity=1, stroke_width=0
                                             ).move_to([-0.2, 0.065, 0]))
        self.leg_r = VGroup(capsule([0.15, 1.08, 0], [0.17, 0.12, 0], 0.24, legs),
                            RoundedRectangle(width=0.34, height=0.13, corner_radius=0.06,
                                             fill_color=shoes, fill_opacity=1, stroke_width=0
                                             ).move_to([0.2, 0.065, 0]))
        # arms (behind torso)
        self.arm_l = VGroup(capsule([-0.43, 1.86, 0], [-0.52, 1.08, 0], 0.2, arm_col, rim, 1),
                            Circle(radius=0.1, fill_color=skin, fill_opacity=1, stroke_width=0
                                   ).move_to([-0.53, 0.99, 0]))
        self.arm_r = VGroup(capsule([0.43, 1.86, 0], [0.52, 1.08, 0], 0.2, arm_col, rim, 1),
                            Circle(radius=0.1, fill_color=skin, fill_opacity=1, stroke_width=0
                                   ).move_to([0.53, 0.99, 0]))
        # torso
        torso_col = "#F4F5F6" if coat else top
        torso = Polygon([-0.47, 2.0, 0], [0.47, 2.0, 0], [0.37, 0.98, 0], [-0.37, 0.98, 0],
                        fill_color=torso_col, fill_opacity=1, stroke_color=rim, stroke_width=1.2)
        torso.round_corners(0.13)
        deco = VGroup()
        if jacket:   # open leather jacket over dark tee
            tee = Polygon([-0.13, 2.0, 0], [0.13, 2.0, 0], [0.1, 0.99, 0], [-0.1, 0.99, 0],
                          fill_color="#3A3E45", fill_opacity=1, stroke_width=0)
            lap_l = Polygon([-0.13, 2.0, 0], [-0.3, 2.0, 0], [-0.1, 1.5, 0],
                            fill_color="#2B2D32", fill_opacity=1, stroke_color="#6A727C", stroke_width=1)
            lap_r = Polygon([0.13, 2.0, 0], [0.3, 2.0, 0], [0.1, 1.5, 0],
                            fill_color="#2B2D32", fill_opacity=1, stroke_color="#6A727C", stroke_width=1)
            zl = Line([-0.1, 1.5, 0], [-0.1, 1.0, 0]).set_stroke("#8A929C", 1.5)
            zr = Line([0.1, 1.5, 0], [0.1, 1.0, 0]).set_stroke("#8A929C", 1.5)
            shine = Line([0.4, 1.9, 0], [0.33, 1.15, 0]).set_stroke("#9AA3AD", 2, opacity=0.6)
            pk = Line([-0.3, 1.32, 0], [-0.18, 1.28, 0]).set_stroke("#6A727C", 1.5)
            deco.add(tee, lap_l, lap_r, zl, zr, shine, pk)
        if coat:
            shirt = Polygon([-0.12, 2.0, 0], [0.12, 2.0, 0], [0.0, 1.55, 0],
                            fill_color=top, fill_opacity=1, stroke_width=0)
            ln = Line([0, 1.55, 0], [0, 1.0, 0]).set_stroke("#B9C0C7", 1.5)
            pocket = Rectangle(width=0.16, height=0.12, stroke_color="#B9C0C7", stroke_width=1.2
                               ).move_to([0.22, 1.5, 0])
            deco.add(shirt, ln, pocket)
        if hoodie:
            hood = Arc(radius=0.2, start_angle=PI, angle=PI).set_stroke("#00000055", 3).move_to([0, 1.9, 0])
            s1 = Line([-0.06, 1.85, 0], [-0.07, 1.6, 0]).set_stroke(WHITE_, 1.5, opacity=0.7)
            s2 = Line([0.06, 1.85, 0], [0.07, 1.6, 0]).set_stroke(WHITE_, 1.5, opacity=0.7)
            deco.add(hood, s1, s2)
        if tie:
            collar = Polygon([-0.14, 2.0, 0], [0.14, 2.0, 0], [0, 1.72, 0], fill_color=WHITE_,
                             fill_opacity=1, stroke_width=0)
            tie_m = Polygon([-0.045, 1.84, 0], [0.045, 1.84, 0], [0.07, 1.3, 0], [0, 1.2, 0],
                            [-0.07, 1.3, 0], fill_color=tie, fill_opacity=1, stroke_width=0)
            deco.add(collar, tie_m)
        neck = Rectangle(width=0.2, height=0.2, fill_color=skin, fill_opacity=1, stroke_width=0
                         ).move_to([0, 2.04, 0])
        # head
        head = Ellipse(width=0.64, height=0.72, fill_color=skin, fill_opacity=1, stroke_width=0
                       ).move_to([0, 2.42, 0])
        ears = VGroup(Circle(radius=0.07, fill_color=skin, fill_opacity=1, stroke_width=0
                             ).move_to([-0.32, 2.4, 0]),
                      Circle(radius=0.07, fill_color=skin, fill_opacity=1, stroke_width=0
                             ).move_to([0.32, 2.4, 0]))
        hair_back, hair_front = VGroup(), VGroup()
        if hair_style != "bald":
            hair_back.add(Ellipse(width=0.72, height=0.66, fill_color=hair, fill_opacity=1,
                                  stroke_width=0).move_to([0, 2.5, 0]))
            band = Polygon([-0.5, 2.9, 0], [0.5, 2.9, 0], [0.5, 2.6, 0], [0.1, 2.66, 0],
                           [-0.5, 2.56, 0])
            try:
                fr = Intersection(head, band, fill_color=hair, fill_opacity=1, stroke_width=0)
            except Exception:
                fr = Ellipse(width=0.6, height=0.22, fill_color=hair, fill_opacity=1,
                             stroke_width=0).move_to([0, 2.7, 0])
            hair_front.add(fr)
        if hair_style == "long":
            hair_back.add(RoundedRectangle(width=0.8, height=0.75, corner_radius=0.2,
                                           fill_color=hair, fill_opacity=1, stroke_width=0
                                           ).move_to([0, 2.22, 0]))
        if hair_style == "bun":
            hair_back.add(Circle(radius=0.16, fill_color=hair, fill_opacity=1, stroke_width=0
                                 ).move_to([0, 2.88, 0]))
        if hair_style == "swept":
            hair_back.add(Ellipse(width=0.7, height=0.34, fill_color=hair, fill_opacity=1,
                                  stroke_width=0).move_to([0.03, 2.72, 0]).rotate(-0.1))
        if beard:
            chin = Polygon([-0.5, 2.21, 0], [0.5, 2.21, 0], [0.5, 1.9, 0], [-0.5, 1.9, 0])
            try:
                hair_front.add(Intersection(head, chin, fill_color=hair, fill_opacity=0.92, stroke_width=0))
            except Exception:
                pass
        # face
        eye_l = Dot([-0.125, 2.43, 0], radius=0.036, color="#17181A")
        eye_r = Dot([0.125, 2.43, 0], radius=0.036, color="#17181A")
        self.brow_l = Line([-0.19, 2.535, 0], [-0.06, 2.545, 0]).set_stroke(hair, 2.5)
        self.brow_r = Line([0.06, 2.545, 0], [0.19, 2.535, 0]).set_stroke(hair, 2.5)
        self.mouth = ArcBetweenPoints([-0.1, 2.25, 0], [0.1, 2.25, 0], angle=0.9).set_stroke("#7A3B2E", 2.5)
        self.mouth_open = Ellipse(width=0.13, height=0.02, fill_color="#5A241C", fill_opacity=0,
                                  stroke_width=0).move_to([0, 2.24, 0])
        self.face = VGroup(eye_l, eye_r, self.brow_l, self.brow_r, self.mouth, self.mouth_open)
        if glasses:
            g1 = RoundedRectangle(width=0.21, height=0.15, corner_radius=0.04, stroke_color="#111214",
                                  stroke_width=2.2, fill_color=WHITE_, fill_opacity=0.12
                                  ).move_to([-0.125, 2.43, 0])
            g2 = g1.copy().move_to([0.125, 2.43, 0])
            br = Line([-0.02, 2.44, 0], [0.02, 2.44, 0]).set_stroke("#111214", 2.2)
            self.face.add(g1, g2, br)
        extra = VGroup()
        if headset:
            band_h = Arc(radius=0.37, start_angle=0.1, angle=PI - 0.2).set_stroke("#30363D", 5
                                                                                 ).move_to([0, 2.62, 0])
            c1 = RoundedRectangle(width=0.12, height=0.22, corner_radius=0.05, fill_color=GREEN,
                                  fill_opacity=1, stroke_width=0).move_to([-0.36, 2.4, 0])
            c2 = c1.copy().move_to([0.36, 2.4, 0])
            mic = Line([-0.36, 2.32, 0], [-0.16, 2.2, 0]).set_stroke("#30363D", 3)
            extra.add(band_h, c1, c2, mic)
        self.sh_l = Dot([-0.43, 1.86, 0], radius=0.01).set_opacity(0)
        self.sh_r = Dot([0.43, 1.86, 0], radius=0.01).set_opacity(0)
        self.hip_l = Dot([-0.15, 1.08, 0], radius=0.01).set_opacity(0)
        self.hip_r = Dot([0.15, 1.08, 0], radius=0.01).set_opacity(0)
        self.head = VGroup(ears, hair_back, head, hair_front, self.face, extra)
        self.body = VGroup(torso, deco)
        self.add(self.leg_l, self.leg_r, self.arm_l, self.arm_r, neck, self.body, self.head,
                 self.sh_l, self.sh_r, self.hip_l, self.hip_r)
        if scale != 1.0:
            self.scale(scale, about_point=ORIGIN)
            for m in self.family_members_with_points():
                if m.get_stroke_width() > 0:
                    m.set_stroke(width=m.get_stroke_width() * scale)

    # ── geometry helpers ──
    @property
    def s(self):
        return self.head[2].width / 0.64

    def feet(self):
        return np.array([self.get_center()[0], self.get_bottom()[1], 0])

    def stand(self, point):
        self.shift(np.array(point, dtype=float) - self.feet())
        return self

    def arm(self, side):
        return self.arm_r if side > 0 else self.arm_l

    def shoulder(self, side):
        return (self.sh_r if side > 0 else self.sh_l).get_center()

    # ── poses (instant) ──
    def pose_arm(self, side, deg):
        """Raise an arm outward by deg (0 = hanging, 90 = horizontal, 150 = up)."""
        self.arm(side).rotate(side * deg * DEGREES, about_point=self.shoulder(side))
        return self

    def look(self, dx=1.0, dy=0.0):
        self.face.shift(np.array([dx * 0.05 * self.s, dy * 0.03 * self.s, 0]))
        return self

    def mood(self, kind="happy"):
        s, c = self.s, self.mouth.get_center()
        sw = self.mouth.get_stroke_width()
        if kind == "happy":
            new = ArcBetweenPoints([-0.11, 0, 0], [0.11, 0, 0], angle=1.3)
        elif kind == "worried":
            new = ArcBetweenPoints([-0.09, 0, 0], [0.09, 0, 0], angle=-1.0)
        elif kind == "shock":
            new = Ellipse(width=0.1, height=0.13)
        else:
            new = Line([-0.08, 0, 0], [0.08, 0, 0])
        new.scale(s).move_to(c).set_stroke("#7A3B2E", sw)
        if kind == "shock":
            new.set_fill("#5A241C", 1)
        self.mouth.become(new)
        tilt = {"worried": 0.28, "shock": -0.2, "happy": 0.0}.get(kind, 0.0)
        for b, sg in ((self.brow_l, 1), (self.brow_r, -1)):
            b.rotate(sg * tilt - getattr(b, "_tilt", 0.0))
            b._tilt = sg * tilt
        return self

    # ── animations ──
    def raise_arm(self, side, deg, **kw):
        return Rotate(self.arm(side), side * deg * DEGREES, about_point=self.shoulder(side), **kw)

    def talking(self, run_time=2.0, amp=26, side=R_, both=False):
        """Mouth flaps and hand gestures for run_time seconds (figure must be stationary)."""
        r0, l0 = self.arm_r.copy(), self.arm_l.copy()
        mo = self.mouth_open
        c0, w0 = mo.get_center().copy(), mo.width
        s = self.s

        def upd(m, a):
            t = a * run_time
            env = np.sin(PI * a) ** 0.5
            o = max(0.0, np.sin(t * 9.0)) * env
            mo.set_fill(opacity=1 if o > 0.08 else 0)
            mo.stretch_to_fit_height(max(0.012, 0.11 * o) * s).move_to(c0)
            ang = amp * DEGREES * env * (0.55 + 0.45 * np.sin(t * 2.4))
            if side > 0 or both:
                self.arm_r.become(r0).rotate(ang, about_point=self.shoulder(R_))
            if side < 0 or both:
                self.arm_l.become(l0).rotate(-ang, about_point=self.shoulder(L_))
            if a >= 1:
                mo.set_fill(opacity=0)
                self.arm_r.become(r0); self.arm_l.become(l0)

        return UpdateFromAlphaFunc(self, upd, run_time=run_time, rate_func=linear)

    def walking(self, vec, run_time=2.0, steps=None):
        """Walk by vec with swinging legs and a small bob."""
        vec = np.array(vec, dtype=float)
        start = self.copy()
        steps = steps or max(2, int(np.linalg.norm(vec) / (0.55 * self.s)))
        s = self.s

        def upd(m, a):
            e = smooth(a)
            m.become(start)
            ph = np.sin(e * steps * PI)
            m.shift(vec * e + UP * 0.05 * s * abs(ph) * (1 if a < 1 else 0))
            if a < 1:
                self.leg_l.rotate(0.38 * ph, about_point=self.hip_l.get_center())
                self.leg_r.rotate(-0.38 * ph, about_point=self.hip_r.get_center())
                self.arm_l.rotate(-0.3 * ph, about_point=self.sh_l.get_center())
                self.arm_r.rotate(0.3 * ph, about_point=self.sh_r.get_center())

        return UpdateFromAlphaFunc(self, upd, run_time=run_time, rate_func=linear)

    def hop(self, h=0.18, run_time=0.45):
        return ApplyMethod(self.shift, UP * h * self.s, rate_func=there_and_back, run_time=run_time)

    def nod(self, run_time=0.5):
        return ApplyMethod(self.head.shift, DOWN * 0.05 * self.s, rate_func=there_and_back,
                           run_time=run_time)


# ───────────────────────── cast ─────────────────────────
def jensen(scale=1.0, young=False):
    """Recurring lead: stylized, fictionalized educational depiction of NVIDIA's co-founder."""
    return Person(skin="#E6B98F", hair="#1B1B1D" if young else "#2A2B2E", top="#141518",
                  legs="#17181B", shoes="#0C0C0D", hair_style="swept", glasses=True,
                  jacket=True, rim="#5F6771", scale=scale)


def young_jensen(scale=0.7):
    """The same character before the jacket: used for childhood and student scenes."""
    return Person(skin="#E6B98F", hair="#1B1B1D", top="#3A6EA5", legs="#2A3038", hair_style="swept",
                  glasses=True, scale=scale)


def engineer(i=0, scale=1.0):
    tops = ["#3B6EA8", "#7A5C99", "#2F8C7A", "#A8643B", "#4E5D6C", "#8C3F4E"]
    hairs = ["#2A1D14", "#3B2A1A", "#111111", "#6B4A2B", "#1C1C1E", "#2E2E2E"]
    styles = ["short", "short", "long", "short", "bun", "short"]
    return Person(skin=SKINS[(i + 1) % 6], hair=hairs[i % 6], top=tops[i % 6],
                  hair_style=styles[i % 6], glasses=(i % 3 == 0), beard=(i % 4 == 3), scale=scale)


def cofounder(i=0, scale=1.0):
    return [Person(skin="#F0CDAA", hair="#5A4632", top="#3F5D7A", hair_style="short", glasses=True,
                   scale=scale),
            Person(skin="#EBC4A0", hair="#2B2118", top="#6A4E7E", hair_style="short", beard=True,
                   scale=scale)][i % 2]


def investor(i=0, scale=1.0):
    return Person(skin=SKINS[(i * 2) % 6], hair=["#8A8F96", "#2A1D14", "#111111"][i % 3],
                  top=["#26303C", "#3A2F2A", "#1F2A33"][i % 3], legs="#1B222B",
                  tie=[RED_, GOLD_, BLUE_][i % 3], hair_style=["short", "short", "bun"][i % 3],
                  glasses=(i % 2 == 1), scale=scale)


def gamer(i=0, scale=1.0):
    return Person(skin=SKINS[(i + 3) % 6], hair=["#2A1D14", "#1B1B1D", "#111111"][i % 3],
                  top=["#7C3AED", "#D9472B", "#1F7A8C"][i % 3], hoodie=True, headset=True,
                  hair_style=["short", "long", "short"][i % 3], scale=scale)


def researcher(i=0, scale=1.0):
    return Person(skin=SKINS[(i + 2) % 6], hair=["#3B2A1A", "#111111", "#7A7F86", "#2A1D14"][i % 4],
                  top=[BLUE_, TEAL_, PURPLE_, AMBER][i % 4], coat=True,
                  hair_style=["bun", "short", "short", "long"][i % 4], glasses=(i % 2 == 0),
                  scale=scale)


def scientist(i=0, scale=1.0):
    """AI scientists: casual academic look."""
    return Person(skin=SKINS[(i + 4) % 6], hair=["#111111", "#4A3220", "#9AA0A6"][i % 3],
                  top=["#35506B", "#5B4B3A", "#3D4A45"][i % 3],
                  hair_style=["short", "long", "short"][i % 3], glasses=(i % 3 != 1),
                  beard=(i % 3 == 2), scale=scale)


def crowd(n, maker, scale=0.5, spacing=0.75, y=0.0, seed=3):
    rng = np.random.default_rng(seed)
    g = VGroup()
    for i in range(n):
        p = maker(i, scale)
        p.stand([(i - (n - 1) / 2) * spacing + rng.uniform(-0.05, 0.05), y, 0])
        g.add(p)
    return g
