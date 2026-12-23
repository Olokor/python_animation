"""Reusable visual components: people, masks, bubbles, diagrams, icons."""
import numpy as np
from manim import *
from .theme import *


def pt(x, y):
    return np.array([x, y, 0.0])


def T(text, size=34, color=C_TEXT, max_w=None, weight=BOLD, slant=NORMAL):
    """Text that is shrunk to fit max_w so it never leaves the frame."""
    t = Text(text, font=FONT, font_size=size, color=color, weight=weight, slant=slant)
    if max_w is not None and t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t


def particles(n=30, seed=0, color=C_GRAY):
    rng = np.random.default_rng(seed)
    dots = VGroup()
    for _ in range(n):
        d = Dot(point=pt(rng.uniform(-7, 7), rng.uniform(-3.8, 3.8)),
                radius=float(rng.uniform(0.02, 0.05)), color=color)
        d.set_opacity(float(rng.uniform(0.2, 0.6)))
        dots.add(d)
    return dots


class Person(VGroup):
    """Simple human silhouette: head circle + rounded torso.
    Note: .head/.body refer to the originals, so use them only on the
    object that was constructed (not on .copy() results)."""

    def __init__(self, color=C_GRAY, height=2.4, **kwargs):
        super().__init__(**kwargs)
        self.head = Circle(radius=0.3, color=color, fill_opacity=1, stroke_width=0)
        self.body = RoundedRectangle(width=1.0, height=1.1, corner_radius=0.45,
                                     color=color, fill_opacity=1, stroke_width=0)
        self.body.next_to(self.head, DOWN, buff=0.08)
        self.add(self.head, self.body)
        self.scale(height / self.height)


def make_mask(smile=True, face_color=C_TEXT, feat_color=C_BG):
    face = Ellipse(width=0.8, height=1.0, fill_opacity=1, stroke_width=0).set_fill(face_color, 1)
    eyes = VGroup(*[Arc(radius=0.09, start_angle=0, angle=PI, color=feat_color,
                        stroke_width=4).move_to(pt(x, 0.17)) for x in (-0.18, 0.18)])
    if smile:
        mouth = Arc(radius=0.24, start_angle=PI + 0.5, angle=PI - 1.0,
                    color=feat_color, stroke_width=4).move_to(pt(0, -0.2))
    else:
        mouth = Arc(radius=0.2, start_angle=0.5, angle=PI - 1.0,
                    color=feat_color, stroke_width=4).move_to(pt(0, -0.25))
    return VGroup(face, eyes, mouth)


def mask_for(person, smile=True, color=C_TEXT):
    m = make_mask(smile, color, C_BG)
    m.scale_to_fit_height(person.head.height * 1.7)
    m.move_to(person.head.get_center())
    return m


def expression(person, smile=False, color=C_RED):
    """Bare face features (no mask) drawn on the person's head."""
    m = make_mask(smile, color, color)
    parts = VGroup(m[1], m[2])
    parts.scale_to_fit_height(person.head.height * 0.55)
    parts.move_to(person.head.get_center())
    return parts


def crack(center, length=0.9, color=C_RED, seed=1):
    rng = np.random.default_rng(seed)
    n = 5
    pts = [center + pt(0, length / 2)]
    for i in range(1, n + 1):
        pts.append(center + pt(rng.uniform(-0.12, 0.12), length / 2 - i * length / n))
    return VMobject(stroke_color=color, stroke_width=3).set_points_as_corners(pts)


def shards(center, r=0.5, n=6, color=C_TEXT):
    g = VGroup()
    for k in range(n):
        a0, a1 = k * TAU / n, (k + 1) * TAU / n
        g.add(Polygon(center, center + r * pt(np.cos(a0), np.sin(a0)),
                      center + r * pt(np.cos(a1), np.sin(a1)),
                      color=color, stroke_width=1).set_fill(color, 0.95))
    return g


def bubble(text, color=C_TEXT, size=26, max_w=4.0):
    t = T(text, size, color, max_w)
    box = RoundedRectangle(width=t.width + 0.5, height=t.height + 0.45, corner_radius=0.2,
                           color=color, stroke_width=3).set_fill(C_BG, 0.9)
    tail = Triangle(color=color, fill_opacity=1, stroke_width=0).scale(0.12).rotate(PI)
    tail.next_to(box, DOWN, buff=-0.02).shift(LEFT * 0.3)
    t.move_to(box)
    return VGroup(box, t, tail)


def node(text, color=C_TEXT, size=22, w=None, fill=C_DARK):
    t = T(text, size, color, (w - 0.3) if w else None)
    box = RoundedRectangle(width=(w if w else t.width + 0.5), height=max(0.7, t.height + 0.4),
                           corner_radius=0.15, color=color, stroke_width=2).set_fill(fill, 0.9)
    t.move_to(box)
    return VGroup(box, t)


def chain(texts, colors=None, w=2.6, size=20, direction=RIGHT, buff=0.7,
          color=C_TEXT, max_total=12.6):
    nodes = VGroup(*[node(t, colors[i] if colors else color, size, w) for i, t in enumerate(texts)])
    nodes.arrange(direction, buff=buff)
    arrows = VGroup(*[Arrow(nodes[i].get_edge_center(direction), nodes[i + 1].get_edge_center(-direction),
                            buff=0.05, color=C_GRAY, stroke_width=3,
                            max_tip_length_to_length_ratio=0.35) for i in range(len(texts) - 1)])
    grp = VGroup(nodes, arrows)
    if grp.width > max_total:
        grp.scale(max_total / grp.width)
    if grp.height > 5.4:
        grp.scale(5.4 / grp.height)
    return nodes, arrows


def chain_anim(nodes, arrows):
    parts = [FadeIn(nodes[0], shift=UP * 0.2)]
    for i, a in enumerate(arrows):
        parts += [GrowArrow(a), FadeIn(nodes[i + 1], shift=UP * 0.2)]
    return Succession(*parts)


def loop_diagram(labels, radius=1.9, color=C_CYAN, size=18, w=2.4, center=ORIGIN):
    n = len(labels)
    nodes = VGroup()
    for i, l in enumerate(labels):
        ang = PI / 2 - i * TAU / n
        nodes.add(node(l, color, size, w).move_to(center + radius * pt(np.cos(ang), np.sin(ang))))
    arrows = VGroup(*[Arrow(nodes[i], nodes[(i + 1) % n], path_arc=-TAU / n, buff=0.12,
                            color=color, stroke_width=3, max_tip_length_to_length_ratio=0.2)
                      for i in range(n)])
    return nodes, arrows


def spotlight(apex, floor_y, spread=1.2, color=C_GOLD, op=0.18):
    return Polygon(apex, pt(apex[0] - spread, floor_y), pt(apex[0] + spread, floor_y),
                   color=color, fill_opacity=op, stroke_width=0)


def crown_shape(w=1.0, color=C_GOLD):
    pts = [(-0.5, 0), (-0.5, 0.55), (-0.25, 0.28), (0, 0.7), (0.25, 0.28), (0.5, 0.55), (0.5, 0)]
    c = Polygon(*[pt(x, y) for x, y in pts], color=color, stroke_width=2).set_fill(color, 0.9)
    c.scale_to_fit_width(w)
    return c


def shield_shape(h=2.0, color=C_CYAN):
    pts = [(-0.5, 0.5), (0.5, 0.5), (0.5, -0.1), (0, -0.7), (-0.5, -0.1)]
    s = Polygon(*[pt(x, y) for x, y in pts], color=color, stroke_width=5).set_fill(color, 0.1)
    s.scale_to_fit_height(h)
    return s


def heart(size=0.5, color=C_RED):
    h = ParametricFunction(
        lambda t: pt(16 * np.sin(t) ** 3,
                     13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)),
        t_range=[0, TAU], color=color)
    h.set_fill(color, 1)
    h.scale_to_fit_height(size)
    return h


def star(r=0.5, color=C_GOLD):
    return Star(n=5, outer_radius=r, inner_radius=r * 0.45, color=color, fill_opacity=1, stroke_width=2)


def mirror(w=1.6, h=2.6, color=C_CYAN):
    frame = RoundedRectangle(width=w, height=h, corner_radius=0.25, color=color,
                             stroke_width=5).set_fill(color, 0.08)
    c = frame.get_center()
    glints = VGroup(Line(c + pt(-0.25 * w, 0.05 * h), c + pt(0.1 * w, 0.35 * h)),
                    Line(c + pt(-0.3 * w, -0.2 * h), c + pt(0.25 * w, 0.3 * h)))
    glints.set_stroke(color, 3, 0.5)
    return VGroup(frame, glints)


def jagged(p1, p2, color=C_RED, n=8, amp=0.25):
    pts = [p1]
    for i in range(1, n):
        f = i / n
        pts.append(p1 + (p2 - p1) * f + pt(0, amp if i % 2 else -amp))
    pts.append(p2)
    return VMobject(stroke_color=color, stroke_width=4).set_points_as_corners(pts)


def icon(name, h=0.9):
    if name == "mask":
        g = make_mask(True, C_TEXT, C_BG)
    elif name == "mirror":
        g = mirror(0.6, 0.95)
    elif name == "silence":
        box = RoundedRectangle(width=1.0, height=0.65, corner_radius=0.2, color=C_GRAY, stroke_width=3)
        g = VGroup(box, VGroup(*[Dot(radius=0.06, color=C_GRAY).move_to(pt(x, 0)) for x in (-0.22, 0, 0.22)]))
    elif name == "badge":
        g = VGroup(star(0.5, C_GOLD), T("V", 24, C_BG))
    elif name == "crown":
        g = crown_shape(1.0)
    elif name == "shield":
        g = shield_shape(1.0)
    elif name == "spot":
        g = VGroup(Polygon(pt(0, 0.5), pt(-0.45, -0.5), pt(0.45, -0.5), color=C_GOLD,
                           fill_opacity=0.3, stroke_width=2))
    elif name == "fear":
        tri = Triangle(color=C_RED, stroke_width=4).scale(0.5)
        g = VGroup(tri, T("!", 36, C_RED).move_to(tri.get_center() + DOWN * 0.05))
    elif name == "grid":
        g = VGroup(*[Square(0.3, color=C_CYAN, stroke_width=3) for _ in range(4)]).arrange_in_grid(2, 2, buff=0.08)
    elif name == "heart":
        g = heart(0.8)
    elif name == "star":
        g = star(0.5)
    elif name == "loop":
        g = Arc(radius=0.4, start_angle=0, angle=TAU * 0.8, color=C_TEAL, stroke_width=4)
        g.add_tip(tip_length=0.15)
    elif name == "eye":
        g = VGroup(Ellipse(width=1.0, height=0.5, color=C_TEXT, stroke_width=3), Dot(radius=0.1, color=C_CYAN))
    elif name == "laugh":
        g = T("HA HA", 28, C_GOLD)
    elif name == "redirect":
        g = Arrow(LEFT * 0.4, RIGHT * 0.4, color=C_TEXT, buff=0)
    elif name == "child":
        g = Person(C_GRAY, 1.0)
    elif name == "comment":
        box = RoundedRectangle(width=1.0, height=0.7, corner_radius=0.15, color=C_TEXT, stroke_width=3)
        g = VGroup(box, Line(pt(-0.3, 0.1), pt(0.3, 0.1)), Line(pt(-0.3, -0.1), pt(0.1, -0.1)))
    else:
        raise ValueError("unknown icon " + name)
    g.scale_to_fit_height(h)
    return g


def clue(ic, text, size=26, max_w=4.2):
    return VGroup(ic, T(text, size, C_TEXT, max_w)).arrange(RIGHT, buff=0.35)


STAGES = [
    ("PART 1", "THE MASK", C_CYAN, "social defenses, projection,\nsilence, virtue,\nself-deception, superiority", "TRUTHS 1-6"),
    ("PART 2", "THE CRACKS", C_GOLD, "unconscious fear, criticism,\nfalse confidence, exaggeration,\ncontrol, performance", "TRUTHS 7-12"),
    ("PART 3", "THE WOUND", C_RED, "pain, reactions to weakness,\nattention, envy,\nchildhood, repeated behavior", "TRUTHS 13-18"),
]


def roadmap_group(detailed=True):
    xs = [-4.4, 0, 4.4]
    circles, lines, labels = VGroup(), VGroup(), VGroup()
    for i, (a, b, col, desc, tr) in enumerate(STAGES):
        c = Circle(radius=0.8, color=col, stroke_width=5).set_fill(C_BG, 1).move_to(pt(xs[i], 0.6))
        circles.add(VGroup(c, T(str(i + 1), 44, col).move_to(c)))
        parts = [T(a, 22, col), T(b, 34, C_TEXT, 3.6)]
        if detailed:
            parts += [T(tr, 20, C_GRAY), T(desc, 18, C_GRAY, 3.9, weight=NORMAL)]
        labels.add(VGroup(*parts).arrange(DOWN, buff=0.18).next_to(c, DOWN, buff=0.3))
    for i in range(2):
        lines.add(Line(circles[i][0].get_right(), circles[i + 1][0].get_left(), color=C_GRAY, stroke_width=4))
    return VGroup(lines, circles, labels), circles, lines, labels
