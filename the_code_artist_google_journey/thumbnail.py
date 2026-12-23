"""YouTube thumbnail, rendered from the film's own components.

    manim -s -r 1280,720 thumbnail.py Thumbnail

Concept: the moment you press Enter. A giant google.com bar, an amber
shockwave from the Enter key, and the hidden machinery of the internet
(DNS, packets, encryption, servers, HTML) bursting out toward the viewer.
Output lands in media/images/thumbnail/.
"""

import numpy as np
from manim import *  # noqa: F401,F403

import theme as T
from components.core import envelope, glow, glow_dot, mono, padlock, panel, text
from components.network import DNSNode, NetworkPacket
from components.servers import ServerRack

BURST = np.array([1.75, -0.95, 0])  # where the Enter key hits


def rays(center, n=34, inner=0.3, outer=11, seed=4):
    rng = np.random.default_rng(seed)
    g = VGroup()
    for i in range(n):
        a = i / n * TAU + rng.uniform(-0.05, 0.05)
        w = rng.uniform(0.025, 0.07)
        c = T.AMBER if i % 3 else T.CYAN
        tri = Polygon(center + inner * np.array([np.cos(a), np.sin(a), 0]),
                      center + outer * np.array([np.cos(a - w), np.sin(a - w), 0]),
                      center + outer * np.array([np.cos(a + w), np.sin(a + w), 0]),
                      stroke_width=0, fill_color=c, fill_opacity=rng.uniform(0.05, 0.16))
        g.add(tri)
    return g


def radial_glow(center, color, radius, steps=14, peak=0.5):
    return VGroup(*[Circle(radius=radius * (1 - k / steps), stroke_width=0, fill_color=color,
                           fill_opacity=peak / steps * 1.6).move_to(center) for k in range(steps)])


def trail(obj, origin, color, width=10):
    """Speed streak from the burst toward a flying object."""
    end = obj.get_center()
    d = end - origin
    u = d / np.linalg.norm(d)
    n = np.array([-u[1], u[0], 0])
    start = origin + d * 0.22
    stop = end - u * (obj.width * 0.4)
    half = width / 100 * max(1.0, obj.width)  # wider streaks behind bigger (nearer) objects
    # a tapered wedge: a point at the burst, full width just behind the object
    return VGroup(*[
        Polygon(start, stop + n * half * s, stop - n * half * s, stroke_width=0,
                fill_color=color, fill_opacity=o)
        for s, o in ((1.0, 0.12), (0.55, 0.22), (0.2, 0.45))
    ])


def outlined(t, w=10):
    return t.set_stroke(BLACK, width=w, background=True)


class Thumbnail(Scene):
    def construct(self):
        self.camera.background_color = ManimColor("#04060F")

        # ── Light: rays + radial glow from the keypress ─────────────────
        self.add(rays(BURST), radial_glow(BURST, T.BLUE, 6.5, peak=0.35), radial_glow(BURST, T.AMBER, 2.6, peak=0.55))
        shock = VGroup(*[Circle(radius=r, stroke_color=T.AMBER, stroke_width=w, stroke_opacity=o).move_to(BURST)
                         for r, w, o in ((0.9, 6, 0.9), (1.5, 3, 0.5), (2.2, 2, 0.25))])
        shock.stretch(0.55, 1, about_point=BURST)
        self.add(shock)

        # ── The internet bursting out: small/far near the key, big/near at the edges
        flying = []
        dns = DNSNode("DNS", "finding the address", color=T.PURPLE, width=3.0).rotate(0.12).scale(0.9).move_to([-2.9, 0.62, 0])
        flying.append((dns, T.PURPLE))
        p1 = NetworkPacket(1, color=T.CYAN).scale(3.0).rotate(-0.25).move_to([4.35, 2.55, 0])
        p2 = NetworkPacket(2, color=T.BLUE).scale(1.9).rotate(0.3).move_to([3.1, 0.95, 0])
        p3 = NetworkPacket(3, color=T.GREEN).scale(1.3).rotate(-0.1).move_to([0.2, 0.55, 0])
        flying += [(p1, T.CYAN), (p2, T.BLUE), (p3, T.GREEN)]
        lock = VGroup(glow(padlock(T.GREEN, 1.0)[0], T.GREEN, layers=4, max_width=30, opacity=0.25),
                      padlock(T.GREEN, 1.0)).scale(1.35).rotate(-0.15).move_to([6.0, 1.05, 0])
        flying.append((lock, T.GREEN))
        rack = ServerRack(units=5, color=T.AMBER, width=1.25, unit_h=0.27).rotate(0.18).move_to([6.0, -2.15, 0])
        flying.append((rack, T.AMBER))
        env = VGroup(glow(envelope(T.AMBER, 1.5)[0], T.AMBER, layers=3, max_width=24, opacity=0.3),
                     envelope(T.AMBER, 1.5)).rotate(-0.3).move_to([3.7, -2.85, 0])
        flying.append((env, T.AMBER))
        ok = VGroup(panel(1.9, 0.75, color=T.GREEN, radius=0.14, stroke=3),
                    mono("200 OK", 30, color=T.GREEN))
        ok[1].move_to(ok[0])
        ok.rotate(0.2).move_to([4.6, -0.2, 0])
        flying.append((ok, T.GREEN))
        tag = outlined(mono("</>", 64, color=T.CYAN), 6).rotate(-0.2).move_to([1.2, -3.2, 0])
        flying.append((tag, T.CYAN))

        flying = [f for f in flying]
        self.add(*[trail(o, BURST, c) for o, c in flying])
        self.add(*[o for o, _ in flying])
        self.add(glow_dot(T.WHITE, 0.16).move_to(BURST))

        # ── The giant address bar, tilted, with Enter being hit ─────────
        bar = RoundedRectangle(corner_radius=0.7, width=8.2, height=1.4, stroke_color=T.CYAN, stroke_width=5,
                               fill_color=ManimColor("#F8FAFC"), fill_opacity=1)
        url = Text("google.com", font=T.MONO, font_size=78, color=ManimColor("#0B1020"), weight="BOLD")
        url.move_to(bar).align_to(bar, LEFT).shift(RIGHT * 1.15)
        lk = padlock(T.GREEN, 0.62).move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.45)
        caret = Rectangle(width=0.07, height=0.85, stroke_width=0, fill_color=T.CYAN, fill_opacity=1)
        caret.next_to(url, RIGHT, buff=0.08)
        bar_group = VGroup(glow(bar, T.CYAN, layers=5, max_width=46, opacity=0.22), bar, lk, url, caret)

        key = RoundedRectangle(corner_radius=0.22, width=2.2, height=1.5, stroke_color=ManimColor("#7C4A03"),
                               stroke_width=4, fill_color=T.AMBER, fill_opacity=1)
        key_top = RoundedRectangle(corner_radius=0.18, width=1.85, height=1.15, stroke_width=0,
                                   fill_color=ManimColor("#FBBF24"), fill_opacity=1).move_to(key).shift(UP * 0.07)
        key_lbl = text("ENTER", 34, color=ManimColor("#1F1300"), weight="BOLD").move_to(key_top)
        enter = VGroup(glow(key, T.AMBER, layers=5, max_width=50, opacity=0.3), key, key_top, key_lbl)
        enter.next_to(bar, RIGHT, buff=-0.1).shift(DOWN * 0.15)

        whole = VGroup(bar_group, enter).scale(0.9).rotate(7 * DEGREES)
        whole.shift(BURST - enter[1].get_center())  # the key sits right on the burst
        self.add(whole)

        # A cursor-hand impression: bold arrow pointing at the key
        cursor = Polygon([0, 0, 0], [0, -1.0, 0], [0.28, -0.73, 0], [0.48, -1.12, 0], [0.62, -1.05, 0],
                         [0.42, -0.67, 0], [0.75, -0.67, 0], stroke_color=BLACK, stroke_width=5,
                         fill_color=WHITE, fill_opacity=1).scale(1.05)
        cursor.move_to(enter[1].get_center() + DOWN * 0.95 + RIGHT * 0.55)
        self.add(cursor)

        # ── Headline ────────────────────────────────────────────────────
        l1 = outlined(text("WHAT REALLY", 100, color=WHITE, weight="BOLD"), 14)
        l2 = outlined(text("HAPPENS?", 140, color=T.AMBER, weight="BOLD"), 16)
        head = VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=-0.05).to_corner(UL, buff=0.35)
        head.rotate(3 * DEGREES)
        self.add(head)

        # ── Vignette to pull the eye inward ─────────────────────────────
        vig = VGroup()
        for k in range(10):
            vig.add(Rectangle(width=14.6 + k * 0.25, height=8.4 + k * 0.25, stroke_color=BLACK,
                              stroke_width=26, stroke_opacity=0.12, fill_opacity=0))
        self.add(vig)
