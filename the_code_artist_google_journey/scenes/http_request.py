"""Chapter 6 — The HTTP Request: Asking Google for a Page."""

from manim import *  # noqa: F401,F403

import narration as N
import theme as T
from components.core import envelope, fit_width, glow, label_box, mono, panel, text
from components.diagrams import CodePanel
from components.handoff import endpoints, hero_rack, secure_tunnel
from scenes.base import CodeArtistScene, typing

W, A, C, P, M = T.WHITE, T.AMBER, T.CYAN, T.PURPLE, T.MUTED

REQUEST_LINES = [
    [("GET", A), (" ", W), ("/", C), (" ", W), ("HTTP/1.1", M)],
    [("Host:", P), (" www.google.com", W)],
    [("Accept:", P), (" text/html", W)],
    [("User-Agent:", P), (" Example Browser", W)],
    [("Accept-Language:", P), (" en-US", W)],
    [("Accept-Encoding:", P), (" gzip, br", W)],
    [("Cookie:", P), (" (small saved data)", W)],
]


def note(s: str, color=T.MUTED):
    return text(s, T.SMALL, color=color)


class HTTPRequest(CodeArtistScene):
    chapter_number = 6
    chapter_title = "The HTTP request"

    def construct(self):
        client, server = endpoints()
        tube, lock = secure_tunnel(client, server)
        self.add(client, server, tube, lock)
        scene_bottom = VGroup(client, server, tube, lock)

        code = CodePanel(REQUEST_LINES, title="request  ·  illustrative HTTP/1.1", size=T.LABEL + 2,
                         min_width=7.6, line_buff=0.24)
        code.move_to(LEFT * 1.9 + UP * 0.45)
        extra = code.lines[4:]
        extra.set_opacity(0)

        # ── The browser writes the request ──────────────────────────────
        with self.vo(N.HTTP[0]):
            self.play(scene_bottom.animate.scale(0.6).to_edge(DOWN, buff=0.35), self.show_tag(), run_time=1.0)
            self.play(FadeIn(code.body), FadeIn(code.header), run_time=0.6)
            for ln in code.lines[:4]:
                self.play(typing(ln, run_time=0.25 + 0.04 * len(ln.family_members_with_points())))

        # Annotation column to the right of the panel
        ann_x = code.body.get_right()[0] + 0.45

        def ann(s, row, color=T.MUTED):
            t = note(s, color)
            t.move_to([ann_x + t.width / 2, code.lines[row].get_y(), 0])
            fit_width(t, 6.9 - ann_x)
            t.move_to([ann_x + t.width / 2, code.lines[row].get_y(), 0])
            return t

        # ── Request line: method, path, version ─────────────────────────
        with self.vo(N.HTTP[1]):
            self.at("method")
            hl = code.highlight(0, 0, color=A)
            a1 = ann("method: GET = retrieve", 0, A)
            self.play(Create(hl), FadeIn(a1, shift=LEFT * 0.2), run_time=0.7)
            self.at("path")
            a2 = ann("path: / = the homepage", 0, C)
            self.play(Transform(hl, code.highlight(0, 2, color=C)), ReplacementTransform(a1, a2), run_time=0.6)
            self.at("version")
            a3 = ann("protocol version", 0, M)
            self.play(Transform(hl, code.highlight(0, 4, color=M)), ReplacementTransform(a2, a3), run_time=0.6)

        # ── Headers ─────────────────────────────────────────────────────
        hdr_brace = Brace(code.lines[1:4], LEFT, color=P, buff=0.15)
        hdr_lbl = text("headers", T.SMALL, color=P).next_to(hdr_brace, LEFT, buff=0.1)
        with self.vo(N.HTTP[2]):
            self.play(FadeOut(hl), FadeOut(a3), GrowFromCenter(hdr_brace), FadeIn(hdr_lbl), run_time=0.8)
            current = None
            for mark, row, s in (("host", 1, "which site: one server can host many"),
                                 ("accept", 2, "content the browser can handle"),
                                 ("agent", 3, "describes the browser")):
                self.at(mark)
                box = code.highlight(row, color=P)
                a = ann(s, row)
                if current is None:
                    self.play(Create(box), FadeIn(a, shift=LEFT * 0.2), run_time=0.6)
                else:
                    self.play(Transform(current[0], box), FadeOut(current[1]), FadeIn(a, shift=LEFT * 0.2), run_time=0.6)
                    box = current[0]
                current = (box, a)

        # ── Real browsers send more; GET has no body ────────────────────
        body_lbl = label_box("Body: empty for a simple GET", color=T.DIM, size=T.SMALL)
        fit_width(body_lbl, 6.9 - (code.body.get_right()[0] + 0.45))
        body_lbl.next_to(code.body, RIGHT, buff=0.45).align_to(code.body, DOWN)
        with self.vo(N.HTTP[3]):
            self.play(FadeOut(current[0]), FadeOut(current[1]), run_time=0.4)
            self.at("cookies")
            for ln in extra:
                ln.set_opacity(1)
                self.play(typing(ln, run_time=0.6))
            self.play(Indicate(code.lines[6], color=T.AMBER), run_time=0.8)
            self.play(FadeIn(body_lbl, shift=LEFT * 0.2), run_time=0.6)

        # ── Caveat: HTTP/2 and HTTP/3 are binary on the wire ────────────
        hexes = VGroup(*[label_box(h, color=T.CYAN, size=T.TINY) for h in
                         ("00 00 1d", "01", "25", "00 00 00 01", "82 87 84 41 8c ...")]).arrange(RIGHT, buff=0.1)
        frame_lbl = text("HTTP/2 and HTTP/3: compact binary frames", T.SMALL, color=T.CYAN)
        binary = VGroup(frame_lbl, hexes).arrange(DOWN, buff=0.18)
        fit_width(binary, 6.9 - (code.body.get_right()[0] + 0.45))
        binary.next_to(code.body, RIGHT, buff=0.45).align_to(code.body, UP)
        with self.vo(N.HTTP[4]):
            self.play(FadeIn(frame_lbl, shift=DOWN * 0.1), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(h, shift=UP * 0.1) for h in hexes], lag_ratio=0.15), run_time=1.2)
            self.play(Circumscribe(code.body, color=T.MUTED, time_width=0.5), run_time=1.4)

        # ── Seal it, send it through the tunnel ─────────────────────────
        env = envelope(T.AMBER, 1.3)
        env_glow = glow(env[0], T.AMBER, layers=3, max_width=16, opacity=0.25)
        letter = VGroup(env_glow, env)
        with self.vo(N.HTTP[5]):
            self.play(FadeOut(VGroup(binary, body_lbl, hdr_brace, hdr_lbl)), scene_bottom.animate.scale(1 / 0.6).move_to(ORIGIN + DOWN * 0.1),
                      run_time=0.9)
            # tube geometry after the move
            t_rect = tube[1]
            start = t_rect.get_left() + RIGHT * 0.8
            end = t_rect.get_right() + LEFT * 0.8
            self.at("seal")
            letter.move_to(code.body)
            # typing() added glyph groups; swap them for the panel itself before morphing
            keep = {self.grid, self.tag, scene_bottom, client, server, tube, lock}
            for m in list(self.mobjects):
                if m not in keep:
                    self.remove(m)
            self.add(code)
            self.play(ReplacementTransform(code, letter), run_time=1.0)
            self.play(letter.animate.scale(0.55).move_to(start), run_time=0.9)
            self.at("send")
            self.sfx("whoosh")
            self.play(letter.animate.move_to(end), run_time=1.6, rate_func=rate_functions.ease_in_out_cubic)
            self.at("arrive")
            self.play(FadeOut(letter, scale=0.3, target_position=server.shell.get_center()),
                      Indicate(server.shell, color=T.AMBER, scale_factor=1.06), run_time=0.8)

        # Into the machine: the server grows into chapter 7's hero rack
        hero = hero_rack()
        self.play(FadeOut(VGroup(client, tube, lock, server.label)), FadeOut(self.tag),
                  Transform(VGroup(server.shell, server.units), VGroup(hero.shell, hero.units)), run_time=1.5)
