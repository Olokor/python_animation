"""Chapter 7 — Inside Google's Infrastructure (conceptual)."""

import random

from manim import *  # noqa: F401,F403

import narration as N
import theme as T
from components.core import envelope, fit_width, glow_dot, label_box, panel, text
from components.diagrams import ResponsePackage, vertical_flow
from components.handoff import hero_rack
from components.servers import DataCenter, ServerRack
from scenes.base import CodeArtistScene

FLOW = ["INCOMING REQUEST", "LOAD BALANCER", "APPLICATION SERVICES", "DATA / CACHING SERVICES", "RESPONSE"]
FLOW_COLORS = [T.AMBER, T.PURPLE, T.BLUE, T.CYAN, T.GREEN]


def node(label: str, color, w: float = 1.9, h: float = 0.8):
    b = panel(w, h, color=color, radius=0.14, stroke=2.2)
    t = text(label, T.TINY + 2, color=T.WHITE, weight="BOLD")
    fit_width(t, w - 0.25)
    t.move_to(b)
    return VGroup(b, t)


def database(color=T.PURPLE, w: float = 1.3, h: float = 1.0):
    top = Ellipse(width=w, height=0.32, stroke_color=color, stroke_width=2.2, fill_color=T.BG_PANEL_2, fill_opacity=1)
    body = Rectangle(width=w, height=h, stroke_width=0, fill_color=T.BG_PANEL_2, fill_opacity=1)
    body.next_to(top.get_center(), DOWN, buff=0)
    sides = VGroup(Line(body.get_corner(UL), body.get_corner(DL)), Line(body.get_corner(UR), body.get_corner(DR)))
    sides.set_stroke(color, 2.2)
    bottom = Arc(radius=1, start_angle=PI, angle=PI, stroke_color=color, stroke_width=2.2)
    bottom.stretch_to_fit_width(w).stretch_to_fit_height(0.16).move_to(body.get_bottom(), aligned_edge=UP).shift(UP * 0.0)
    return VGroup(body, sides, bottom, top)


class ServerInfrastructure(CodeArtistScene):
    chapter_number = 7
    chapter_title = "Inside the infrastructure"

    def blink(self, leds, n: int = 12, seed: int = 1):
        rng = random.Random(seed)
        picks = rng.sample(list(leds), min(n, len(leds)))
        cols = [T.GREEN, T.CYAN, T.AMBER]
        return LaggedStart(*[Indicate(l, color=rng.choice(cols), scale_factor=1.8) for l in picks], lag_ratio=0.08)

    def construct(self):
        hero = hero_rack()
        self.add(hero)

        # ── Pull back into the data hall ────────────────────────────────
        hall = DataCenter(n_rows=4, racks_per_row=7, color=T.BLUE)
        front_mid = hall.rows[0][3]
        with self.vo(N.SERVERS[0]):
            self.play(self.show_tag(), run_time=0.4)
            self.at("hall")
            self.play(Transform(hero, front_mid.copy().set_stroke(color=T.AMBER)), FadeIn(hall.floor),
                      run_time=1.6)
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in hall.rows], lag_ratio=0.25), run_time=1.6)
            self.play(self.blink(hall.all_leds(), 24, 1), run_time=2.0)

        # ── Conceptual map + the gateway ────────────────────────────────
        disclaimer = text("Conceptual illustration of large-scale web services, not Google's private architecture",
                          T.TINY + 2, color=T.MUTED).to_edge(DOWN, buff=0.22)
        fit_width(disclaimer, 12.5)
        boxes, arrows = vertical_flow(FLOW, FLOW_COLORS, box_w=3.5, box_h=0.62, buff=0.32, size=T.TINY + 2)
        flow = VGroup(boxes, arrows).to_edge(LEFT, buff=0.45).shift(DOWN * 0.15)
        for b in boxes:
            b.set_opacity(0.35)
        gateway = node("EDGE GATEWAY", T.AMBER, w=1.7).move_to([-0.9, 0, 0])
        req = VGroup(envelope(T.AMBER, 0.7)).move_to([-2.4, 0, 0])

        def light(i):
            return [boxes[i].animate.set_opacity(1), *[boxes[j].animate.set_opacity(0.35) for j in range(len(boxes)) if j != i]]

        with self.vo(N.SERVERS[1]):
            self.play(FadeOut(hall), FadeOut(hero), run_time=1.0)
            self.play(FadeIn(disclaimer, shift=UP * 0.1), FadeIn(flow, shift=RIGHT * 0.3), run_time=1.0)
            self.at("gateway")
            self.play(*light(0), FadeIn(gateway), FadeIn(req, shift=RIGHT * 0.5), run_time=0.8)
            self.play(req.animate.move_to(gateway).scale(0.6), run_time=0.8)
            self.play(FadeOut(req), Indicate(gateway, color=T.AMBER), run_time=0.5)

        # ── Load balancing ──────────────────────────────────────────────
        lb = VGroup(Circle(radius=0.5, stroke_color=T.PURPLE, stroke_width=3, fill_color=T.BG_PANEL, fill_opacity=1),
                    text("LB", T.LABEL, color=T.PURPLE, weight="BOLD")).move_to([1.0, 0, 0])
        lb_lbl = text("Load balancer", T.TINY + 2, color=T.MUTED).next_to(lb, DOWN, buff=0.15)
        apps = VGroup(*[ServerRack(units=4, color=T.BLUE, width=1.0, unit_h=0.2) for _ in range(4)])
        ys = [2.45, 0.85, -0.75, -2.35]
        for a, yy in zip(apps, ys):
            a.move_to([3.0, yy, 0])
        g_lb = Line(gateway.get_right(), lb.get_left(), stroke_color=T.DIM, stroke_width=2)
        lb_links = VGroup(*[Line(lb.get_right(), a.get_left(), stroke_color=T.DIM, stroke_width=2) for a in apps])
        with self.vo(N.SERVERS[2]):
            self.at("lb")
            self.play(*light(1), GrowFromCenter(lb), FadeIn(lb_lbl), Create(g_lb), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(a, shift=LEFT * 0.2) for a in apps], lag_ratio=0.15), Create(lb_links),
                      run_time=1.0)
            # a stream of requests, spread round-robin
            for k in range(8):
                d = glow_dot(T.AMBER, 0.06).move_to(gateway.get_right())
                tgt = apps[k % 4].get_left()
                self.play(MoveAlongPath(d, VMobject().set_points_as_corners([gateway.get_right(), lb.get_center(), tgt])),
                          run_time=0.35, rate_func=linear)
                self.remove(d)
            self.at("fail")
            dead = apps[2]
            x = Cross(dead, stroke_color=T.RED, stroke_width=5, scale_factor=0.8)
            self.play(dead.shell.animate.set_stroke(T.RED), Create(x), lb_links[2].animate.set_stroke(T.RED, opacity=0.4),
                      run_time=0.6)
            for k in range(6):
                d = glow_dot(T.AMBER, 0.06).move_to(gateway.get_right())
                tgt = apps[[0, 1, 3][k % 3]].get_left()
                self.play(MoveAlongPath(d, VMobject().set_points_as_corners([gateway.get_right(), lb.get_center(), tgt])),
                          run_time=0.3, rate_func=linear)
                self.remove(d)

        # ── Application services, data and cache ────────────────────────
        chosen = apps[1]
        svc = node("ANOTHER SERVICE", T.BLUE, w=1.8, h=0.7).move_to([5.6, 2.1, 0])
        cache = node("CACHE  (fast)", T.CYAN, w=1.8, h=0.7).move_to([5.6, 0.6, 0])
        db = database(T.PURPLE).move_to([5.6, -1.2, 0])
        db_lbl = text("DATABASE", T.TINY + 2, color=T.PURPLE, weight="BOLD").next_to(db, DOWN, buff=0.12)
        calls = VGroup(*[Line(chosen.get_right(), t.get_left(), stroke_color=T.DIM, stroke_width=2)
                         for t in (svc, cache, db)])
        with self.vo(N.SERVERS[3]):
            self.at("app")
            self.play(*light(2), FadeOut(x), dead.shell.animate.set_stroke(T.BLUE),
                      lb_links[2].animate.set_stroke(T.DIM, opacity=1), chosen.shell.animate.set_stroke(T.AMBER, 3),
                      run_time=0.7)
            self.play(FadeIn(svc, shift=LEFT * 0.2), Create(calls[0]), run_time=0.7)
            self.play(ShowPassingFlash(calls[0].copy().set_stroke(T.AMBER, 5), time_width=0.5), run_time=0.7)
            self.at("data")
            self.play(*light(3), FadeIn(cache, shift=LEFT * 0.2), FadeIn(db, shift=LEFT * 0.2), FadeIn(db_lbl),
                      Create(calls[1]), Create(calls[2]), run_time=0.9)
            self.play(ShowPassingFlash(calls[2].copy().set_stroke(T.PURPLE, 5), time_width=0.5), run_time=1.1)
            self.play(ShowPassingFlash(calls[1].copy().set_stroke(T.CYAN, 5), time_width=0.5),
                      Flash(cache, color=T.CYAN, flash_radius=1.0), run_time=0.5)

        # ── Everything in parallel ──────────────────────────────────────
        all_leds = VGroup(*[l for a in apps for l in a.leds])
        everything_links = VGroup(lb_links, calls, g_lb)
        with self.vo(N.SERVERS[4]):
            self.at("parallel")
            flashes = [ShowPassingFlash(l.copy().set_stroke(T.CYAN, 4), time_width=0.4) for l in everything_links.family_members_with_points()]
            self.play(*flashes, self.blink(all_leds, 16, 3), run_time=1.6)
            self.play(*[ShowPassingFlash(l.copy().set_stroke(T.GREEN, 4), time_width=0.4)
                        for l in everything_links.family_members_with_points()],
                      self.blink(all_leds, 16, 5), run_time=1.6)
            one = label_box("Many machines acting like one", color=T.CYAN, size=T.SMALL)
            one.move_to([-4.65, -2.95, 0])
            self.play(FadeIn(one, shift=UP * 0.1), run_time=0.6)

        # ── The response comes together ─────────────────────────────────
        pkg = ResponsePackage(width=2.6)
        pkg_small = pkg.copy().scale(0.55).move_to(chosen.get_center() + RIGHT * 0.0)
        with self.vo(N.SERVERS[5]):
            self.at("package")
            self.play(*light(4), FadeOut(one), run_time=0.5)
            pieces = VGroup(*[p.copy().scale(0.5).move_to(src.get_center())
                              for p, src in zip(pkg_small.layers, (svc, cache, db, chosen))])
            self.play(FadeIn(pieces, scale=0.5), run_time=0.6)
            self.play(Transform(pieces, pkg_small.layers), FadeIn(pkg_small.crate), FadeIn(pkg_small.halo), run_time=1.2)
            self.at("return")
            rest = self.others(pieces, pkg_small.crate, pkg_small.halo)
            self.play(*[FadeOut(m) for m in rest],
                      ReplacementTransform(VGroup(pkg_small.halo, pkg_small.crate, pieces), pkg), run_time=1.4)
