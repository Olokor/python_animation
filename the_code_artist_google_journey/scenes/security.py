"""Chapter 5 — Establishing a Secure Connection."""

from manim import *  # noqa: F401,F403

import narration as N
import theme as T
from components.core import (
    check_mark, fit_width, glow_dot, key_icon, label_box, mono, padlock, panel, person_icon, speech_bubble, text,
)
from components.diagrams import Certificate
from components.handoff import endpoints, secure_tunnel
from scenes.base import CodeArtistScene


def stack(layers, colors, w: float = 3.4):
    boxes = VGroup()
    for name, c in zip(layers, colors):
        b = panel(w, 0.62, color=c, radius=0.1, stroke=2)
        t = text(name, T.SMALL + 2, color=T.WHITE, weight="BOLD").move_to(b)
        fit_width(t, w - 0.3)
        boxes.add(VGroup(b, t))
    return boxes.arrange(DOWN, buff=0.12)


class SecureConnection(CodeArtistScene):
    chapter_number = 5
    chapter_title = "Establishing a secure connection"

    def construct(self):
        client, server = endpoints()
        self.add(client, server)
        y = client.monitor.get_y()
        left_x = client.monitor.get_right()[0] + 0.3
        right_x = server.shell.get_left()[0] - 0.3

        # ── Plain HTTP can be read on the way ───────────────────────────
        wire = DashedLine([left_x, y, 0], [right_x, y, 0], stroke_color=T.DIM, dash_length=0.15)
        msg = label_box("password=sunflower42", color=T.RED, size=T.SMALL)
        snoop = person_icon(T.RED, 0.9).move_to([0, y - 1.9, 0])
        snoop_lbl = text("Anyone on the path", T.TINY + 2, color=T.RED).next_to(snoop, DOWN, buff=0.12)
        seen = msg.copy().scale(0.8).next_to(snoop, UP, buff=0.25)
        http_lbl = text("HTTP", T.HEADING, color=T.WHITE, weight="BOLD").next_to(wire, UP, buff=1.1)
        tls_lbl = text("HTTPS = HTTP + TLS", T.HEADING, color=T.GREEN, weight="BOLD").move_to(http_lbl)
        with self.vo(N.SECURITY[0]):
            self.play(Create(wire), FadeIn(http_lbl, shift=DOWN * 0.1), self.show_tag(), run_time=1.0)
            self.at("plain")
            msg.move_to([left_x + msg.width / 2, y + 0.55, 0])
            self.play(FadeIn(msg), FadeIn(snoop), FadeIn(snoop_lbl), run_time=0.6)
            self.play(msg.animate.move_to([0, y + 0.55, 0]), run_time=1.0)
            self.play(TransformFromCopy(msg, seen), run_time=0.8)
            self.play(msg.animate.move_to([right_x - msg.width / 2, y + 0.55, 0]),
                      Wiggle(seen), run_time=1.0)
            self.at("tls")
            self.play(FadeOut(VGroup(msg, seen, snoop, snoop_lbl)), ReplacementTransform(http_lbl, tls_lbl),
                      wire.animate.set_stroke(T.GREEN), run_time=1.0)

        # ── TCP three-way handshake ─────────────────────────────────────
        tcp_title = text("TCP THREE-WAY HANDSHAKE", T.LABEL, color=T.CYAN, weight="BOLD").to_edge(UP, buff=0.9)
        rows_y = [y + 1.0, y - 0.1, y - 1.2]
        specs = [("SYN", T.CYAN, 1, "I'd like to talk"), ("SYN-ACK", T.PURPLE, -1, "I hear you, let's talk"),
                 ("ACK", T.CYAN, 1, "Confirmed")]
        arrows = VGroup()
        for (lbl, c, d, gloss), yy in zip(specs, rows_y):
            a, b = ([left_x, yy, 0], [right_x, yy, 0]) if d > 0 else ([right_x, yy, 0], [left_x, yy, 0])
            ar = Arrow(a, b, buff=0, stroke_width=3, color=c, max_tip_length_to_length_ratio=0.03)
            tag = VGroup(mono(lbl, T.LABEL, color=c), text(gloss, T.TINY + 2, color=T.MUTED)).arrange(RIGHT, buff=0.3)
            tag.next_to(ar, UP, buff=0.1)
            arrows.add(VGroup(ar, tag))
        open_lbl = label_box("Connection open", color=T.GREEN, size=T.SMALL).next_to(arrows, DOWN, buff=0.35)
        with self.vo(N.SECURITY[1]):
            self.play(FadeOut(tls_lbl), FadeOut(wire), FadeIn(tcp_title, shift=DOWN * 0.1), run_time=0.8)
            for mark, row in zip(["syn", "synack", "ack"], arrows):
                self.at(mark)
                dot = glow_dot(row[0].get_color(), 0.08).move_to(row[0].get_start())
                self.add(dot)
                self.play(GrowArrow(row[0]), dot.animate.move_to(row[0].get_end()), FadeIn(row[1], shift=UP * 0.1),
                          run_time=0.9)
                self.remove(dot)
            self.play(FadeIn(open_lbl, scale=0.9), run_time=0.5)

        # ── TLS handshake: hello, then the certificate ──────────────────
        hs_title = text("TLS HANDSHAKE", T.LABEL, color=T.GREEN, weight="BOLD").to_edge(UP, buff=0.9)
        c_hello = label_box("Here's what I support", color=T.CYAN, size=T.SMALL).move_to([-1.3, y + 1.0, 0])
        s_hello = label_box("Let's use these settings", color=T.PURPLE, size=T.SMALL).move_to([1.3, y - 0.1, 0])
        ask = speech_bubble("Can I trust this server?", size=T.LABEL).next_to(client, UP, buff=0.2).shift(RIGHT * 1.4)
        cert = Certificate().scale(0.75).move_to([1.4, y - 0.6, 0])
        with self.vo(N.SECURITY[2]):
            self.play(FadeOut(VGroup(arrows, open_lbl)), ReplacementTransform(tcp_title, hs_title), run_time=0.8)
            self.at("hello")
            self.play(FadeIn(c_hello, shift=RIGHT * 0.6), run_time=0.7)
            self.play(FadeIn(s_hello, shift=LEFT * 0.6), run_time=0.7)
            self.play(FadeOut(VGroup(c_hello, s_hello)), GrowFromPoint(ask, client.get_top()), run_time=0.8)
            self.at("cert")
            self.play(FadeIn(cert, shift=LEFT * 1.5), run_time=1.0)

        # ── Inside the certificate ──────────────────────────────────────
        self.frame.save_state()
        proof = text("Server proves it holds the matching private key", T.SMALL, color=T.GREEN)
        with self.vo(N.SECURITY[3]):
            self.at("zoomcert")
            self.play(FadeOut(ask), cert.animate.scale(1.25).move_to(ORIGIN + DOWN * 0.3), run_time=0.8)
            self.play(self.frame.animate.scale(0.62).move_to(cert), run_time=1.2)
            hl = SurroundingRectangle(cert.f_domain, color=T.CYAN, buff=0.1, corner_radius=0.06)
            self.play(Create(hl), run_time=0.6)
            for mark, field, col in (("issuer", cert.f_issuer, T.PURPLE), ("validity", cert.f_valid, T.AMBER)):
                self.at(mark)
                self.play(Transform(hl, SurroundingRectangle(field, color=col, buff=0.1, corner_radius=0.06)),
                          run_time=0.6)
            self.at("verify")
            checks = VGroup(*[check_mark(T.GREEN, 0.45).next_to(f, RIGHT, buff=0.35)
                              for f in (cert.f_domain, cert.f_issuer, cert.f_valid)])
            self.play(FadeOut(hl), LaggedStart(*[Create(c) for c in checks], lag_ratio=0.35), run_time=1.4)
            proof.next_to(cert, DOWN, buff=0.3)
            fit_width(proof, cert.width)
            self.play(Indicate(cert.seal, color=T.GREEN, scale_factor=1.3), FadeIn(proof, shift=UP * 0.1),
                      run_time=1.0)

        # ── Key agreement: a shared secret that never travels ───────────
        c_piece = VGroup(key_icon(T.CYAN, 0.9), text("client's piece", T.TINY + 2, color=T.CYAN)).arrange(DOWN, buff=0.12)
        s_piece = VGroup(key_icon(T.PURPLE, 0.9), text("server's piece", T.TINY + 2, color=T.PURPLE)).arrange(DOWN, buff=0.12)
        c_piece.next_to(client, UP, buff=0.35)
        s_piece.next_to(server, UP, buff=0.35)
        c_secret = key_icon(T.GREEN, 1.0).next_to(client, DOWN, buff=0.3)
        s_secret = key_icon(T.GREEN, 1.0).next_to(server, DOWN, buff=0.3)
        same = text("same shared secret on both sides", T.SMALL, color=T.GREEN).move_to([0, c_secret.get_y(), 0])
        never = VGroup(key_icon(T.GREEN, 0.7), text("never sent", T.TINY + 2, color=T.RED)).arrange(RIGHT, buff=0.2)
        never.move_to([0, y + 0.1, 0])
        cross = Cross(never[0], stroke_color=T.RED, stroke_width=4, scale_factor=0.9)
        with self.vo(N.SECURITY[4]):
            self.play(Restore(self.frame), FadeOut(VGroup(cert, checks, proof)), run_time=1.2)
            self.at("keys")
            self.play(FadeIn(c_piece, shift=DOWN * 0.2), FadeIn(s_piece, shift=DOWN * 0.2), run_time=0.8)
            swap_c = c_piece[0].copy()
            swap_s = s_piece[0].copy()
            self.play(swap_c.animate.move_to(s_piece[0]).set_opacity(0.4),
                      swap_s.animate.move_to(c_piece[0]).set_opacity(0.4), run_time=1.4)
            self.play(FadeOut(VGroup(swap_c, swap_s)), TransformFromCopy(VGroup(c_piece[0]), c_secret),
                      TransformFromCopy(VGroup(s_piece[0]), s_secret), run_time=1.0)
            self.play(FadeIn(same), FadeIn(never), Create(cross), run_time=0.9)
            sk = text("session keys derived", T.TINY + 2, color=T.MUTED)
            sk.next_to(same, DOWN, buff=0.15)
            self.play(FadeIn(sk), run_time=0.6)
        note = VGroup(same, never, cross, sk)

        # ── Symmetric encryption of the actual traffic ──────────────────
        plain = label_box("GET / HTTP/1.1", color=T.AMBER, size=T.SMALL)
        cipher = label_box("8f1c a93e 07bd 52f1", color=T.GREEN, size=T.SMALL)
        plain.move_to([left_x + 1.5, y + 0.6, 0])
        cipher.move_to(plain)
        lock = padlock(T.GREEN, 0.35)
        tamper = VGroup(Cross(stroke_color=T.RED, stroke_width=5, scale_factor=0.25),
                        text("tampering detected", T.TINY + 2, color=T.RED)).arrange(RIGHT, buff=0.15)
        with self.vo(N.SECURITY[5]):
            self.play(FadeOut(VGroup(c_piece, s_piece, note)), c_secret.animate.next_to(client, DOWN, buff=0.3),
                      run_time=0.6)
            self.play(FadeIn(plain, shift=UP * 0.2), run_time=0.6)
            self.at("encrypt")
            self.play(Transform(plain, cipher), FadeIn(lock.next_to(cipher, UP, buff=0.1)), run_time=0.9)
            msg = VGroup(plain, lock)
            self.play(msg.animate.move_to([right_x - 1.5, y + 0.75, 0]), run_time=1.4)
            self.at("decrypt")
            opened = label_box("GET / HTTP/1.1", color=T.AMBER, size=T.SMALL).move_to(plain)
            self.play(Transform(plain, opened), FadeOut(lock), Indicate(s_secret, color=T.GREEN), run_time=0.9)
            tamper.next_to(plain, DOWN, buff=0.35)
            self.play(Wiggle(plain), FadeIn(tamper), run_time=1.0)

        # ── HTTP/3 over QUIC ────────────────────────────────────────────
        left_stack = stack(["HTTP/1.1 or HTTP/2", "TLS", "TCP"], [T.AMBER, T.GREEN, T.CYAN])
        right_stack = stack(["HTTP/3", "QUIC  (TLS 1.3 built in)", "UDP"], [T.AMBER, T.GREEN, T.BLUE])
        lt = text("Traditional", T.SMALL, color=T.MUTED)
        rt = text("Modern option", T.SMALL, color=T.MUTED)
        cols = VGroup(VGroup(lt, left_stack).arrange(DOWN, buff=0.25),
                      VGroup(rt, right_stack).arrange(DOWN, buff=0.25)).arrange(RIGHT, buff=1.2).move_to(DOWN * 0.1)
        depends = text("What you get depends on browser and server support", T.SMALL, color=T.MUTED).next_to(cols, DOWN, buff=0.45)
        with self.vo(N.SECURITY[6]):
            self.play(FadeOut(VGroup(plain, tamper, c_secret, s_secret)), FadeOut(hs_title),
                      FadeOut(client), FadeOut(server), run_time=0.7)
            self.at("quic")
            self.play(FadeIn(cols[0], shift=UP * 0.2), run_time=0.8)
            self.play(FadeIn(cols[1], shift=UP * 0.2), run_time=0.8)
            self.play(Circumscribe(right_stack[1], color=T.GREEN), run_time=1.2)
            self.play(FadeIn(depends, shift=UP * 0.1), run_time=0.7)

        # ── The secure tunnel ───────────────────────────────────────────
        tube, tlock = secure_tunnel(client, server)
        with self.vo(N.SECURITY[7]):
            self.play(FadeOut(VGroup(cols, depends)), FadeIn(client), FadeIn(server),
                      run_time=0.8)
            self.at("tunnel")
            self.sfx("lock")
            self.play(GrowFromCenter(tube), run_time=1.2)
            self.play(FadeIn(tlock, shift=DOWN * 0.2), run_time=0.6)
            self.play(Indicate(tlock, color=T.GREEN), run_time=0.8)
        self.play(FadeOut(self.tag), run_time=0.5)
