"""Chapter 3 — DNS: Finding Google's Address."""

from manim import *  # noqa: F401,F403

import narration as N
import theme as T
from components.core import (
    counter, fit_width, glow_dot, label_box, mono, panel, person_icon, speech_bubble, text,
)
from components.handoff import hostname_hero, ip_destination
from components.network import Computer, DNSNode
from components.servers import ServerRack
from scenes.base import CodeArtistScene


def contact_row(name: str, value: str, value_color=T.WHITE, w: float = 6.0):
    nm = text(name, T.BODY, color=T.WHITE, weight="BOLD")
    val = mono(value, T.LABEL, color=value_color)
    row_box = panel(w, 0.7, color=T.DIM, fill=T.BG, radius=0.1, stroke=1.2)
    nm.move_to(row_box).align_to(row_box, LEFT).shift(RIGHT * 0.3)
    val.move_to(row_box).align_to(row_box, RIGHT).shift(LEFT * 0.3)
    return VGroup(row_box, nm, val)


class DNSResolution(CodeArtistScene):
    chapter_number = 3
    chapter_title = "DNS: finding Google's address"

    def construct(self):
        hero = hostname_hero()
        self.add(hero)

        # ── "I know Google's name, but where is it?" ───────────────────
        person = person_icon(T.CYAN, 1.3).move_to(LEFT * 4.5 + DOWN * 1.2)
        bubble = speech_bubble("I know Google's name, but where is it?", size=T.BODY)
        bubble.next_to(person, UR, buff=0.1).shift(LEFT * 0.4)
        with self.vo(N.DNS[0]):
            self.play(hero.animate.scale(0.7).to_edge(UP, buff=1.0), self.show_tag(), run_time=1.0)
            self.at("ask")
            self.play(FadeIn(person, shift=UP * 0.3), run_time=0.6)
            self.play(GrowFromPoint(bubble, person.get_top()), run_time=0.8)

        # ── Contact book analogy ────────────────────────────────────────
        book_title = text("CONTACTS", T.LABEL, color=T.MUTED, weight="BOLD")
        rows = VGroup(
            contact_row("Mum", "+234 803 ••• ••••"),
            contact_row("Ada", "+234 812 ••• ••••"),
            contact_row("GOOGLE", "?  ?  ?", value_color=T.RED),
        ).arrange(DOWN, buff=0.18)
        book_inner = VGroup(book_title, rows).arrange(DOWN, buff=0.3)
        book = panel(book_inner.width + 0.7, book_inner.height + 0.6, color=T.CYAN, radius=0.2, stroke=2.5)
        book_inner.move_to(book)
        contact = VGroup(book, book_inner).move_to(RIGHT * 2.2 + DOWN * 0.5)
        with self.vo(N.DNS[1]):
            self.play(FadeOut(bubble), person.animate.scale(0.8).move_to(LEFT * 5.2 + DOWN * 0.5), run_time=0.6)
            self.at("book")
            self.play(FadeIn(book, scale=0.9), Write(book_title), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows[:2]], lag_ratio=0.3), run_time=0.9)
            self.play(FadeIn(rows[2][0]), ReplacementTransform(hero, rows[2][1]), run_time=1.0)
            self.at("missing")
            self.play(FadeIn(rows[2][2], scale=1.3), run_time=0.5)
            self.play(Wiggle(rows[2][2]), rows[2][0].animate.set_stroke(T.RED), run_time=1.0)
            ip_note = text("Computers need the number: an IP address", T.LABEL, color=T.AMBER)
            ip_note.next_to(contact, DOWN, buff=0.35)
            self.play(FadeIn(ip_note, shift=UP * 0.1), run_time=0.6)

        # ── The contact book becomes the DNS directory ──────────────────
        d_title = text("DNS  ·  THE INTERNET'S DIRECTORY", T.LABEL, color=T.PURPLE, weight="BOLD")
        d_rows = VGroup(
            contact_row("example.org", "93.184.x.x", value_color=T.CYAN),
            contact_row("wikipedia.org", "208.80.x.x", value_color=T.CYAN),
            contact_row("google.com", "?  ?  ?", value_color=T.RED),
        ).arrange(DOWN, buff=0.18)
        for r in d_rows:
            r[1].become(mono(r[1].text, T.LABEL, color=T.WHITE).move_to(r[1]).align_to(r[0], LEFT).shift(RIGHT * 0.3))
        d_inner = VGroup(d_title, d_rows).arrange(DOWN, buff=0.3)
        d_box = panel(d_inner.width + 0.7, d_inner.height + 0.6, color=T.PURPLE, radius=0.2, stroke=2.5)
        d_inner.move_to(d_box)
        directory = VGroup(d_box, d_inner).move_to(contact)
        servers_hint = VGroup(*[
            ServerRack(units=3, color=T.PURPLE, width=0.8) for _ in range(7)
        ]).arrange(RIGHT, buff=0.25).next_to(directory, DOWN, buff=0.45)
        with self.vo(N.DNS[2]):
            self.play(FadeOut(ip_note), FadeOut(person), run_time=0.5)
            self.play(ReplacementTransform(contact, directory), run_time=1.4)
            self.at("directory")
            self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in servers_hint], lag_ratio=0.15),
                      run_time=1.2)
            self.play(LaggedStart(*[Indicate(s, color=T.PURPLE, scale_factor=1.1) for s in servers_hint],
                                  lag_ratio=0.12), run_time=1.2)

        # ── The simplified resolution journey ───────────────────────────
        banner = text("A SIMPLIFIED DNS RESOLUTION JOURNEY", T.SMALL, color=T.MUTED, weight="BOLD").to_corner(UR, buff=0.45)
        computer = Computer("YOUR COMPUTER", color=T.CYAN, scale=0.85).move_to([-5.4, -0.9, 0])
        local_cache = label_box("Browser + OS cache", color=T.DIM, size=T.TINY + 2).next_to(computer, UP, buff=0.3)
        resolver = DNSNode("DNS RESOLVER", "Your ISP or a public service", color=T.CYAN, width=3.7).move_to([-1.55, -0.9, 0])
        root = DNSNode("ROOT DNS SERVER", "Knows who runs each TLD", width=4.3).move_to([3.95, 2.0, 0])
        tld = DNSNode(".COM TLD SERVER", "Knows each domain's nameservers", width=4.3).move_to([3.95, 0.55, 0])
        auth = DNSNode("AUTHORITATIVE NAMESERVER", "Holds google.com's records", width=4.3).move_to([3.95, -0.9, 0])
        rec_a = VGroup(mono("google.com", T.SMALL, color=T.WHITE), mono("A", T.SMALL, color=T.AMBER),
                       mono("142.250.x.x", T.SMALL, color=T.CYAN)).arrange(RIGHT, buff=0.35)
        rec_aaaa = VGroup(mono("google.com", T.SMALL, color=T.WHITE), mono("AAAA", T.SMALL, color=T.AMBER),
                          mono("2607:f8b0:x::x", T.SMALL, color=T.CYAN)).arrange(RIGHT, buff=0.35)
        rec_aaaa[1].align_to(rec_a[1], LEFT)
        rec_aaaa[2].next_to(rec_aaaa[1], RIGHT, buff=0.35)
        recs = VGroup(rec_a, rec_aaaa).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        rec_title = text("DNS RECORD", T.TINY + 2, color=T.GREEN, weight="BOLD")
        rec_inner = VGroup(rec_title, recs).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        rec_box = panel(4.3, rec_inner.height + 0.4, color=T.GREEN, radius=0.14, stroke=2)
        fit_width(rec_inner, 3.9)
        rec_inner.move_to(rec_box)
        record = VGroup(rec_box, rec_inner).move_to([3.95, -2.75, 0])
        rec_aaaa.set_opacity(0)
        illus = text("Illustrative addresses: real ones vary by location and change over time",
                     T.TINY, color=T.MUTED).to_edge(DOWN, buff=0.25)

        def link(a, b, color=T.DIM):
            return Line(a.get_right() if a.get_x() < b.get_x() else a.get_left(),
                        b.get_left() if a.get_x() < b.get_x() else b.get_right(),
                        stroke_color=color, stroke_width=2, stroke_opacity=0.6)

        hier = VGroup(*[Arrow(n1.get_bottom(), n2.get_top(), buff=0.05, stroke_width=2.5, color=T.PURPLE,
                              max_tip_length_to_length_ratio=0.25)
                        for n1, n2 in ((root, tld), (tld, auth), (auth, record))])

        def bounce(src, dst, color, label: str | None = None, run_time: float = 0.9):
            """Query packet src -> dst, optional referral label riding the reply."""
            p = glow_dot(color, 0.09)
            a = src.get_right() if src.get_x() < dst.get_x() else src.get_left()
            b = dst.get_left() if src.get_x() < dst.get_x() else dst.get_right()
            p.move_to(a)
            self.add(p)
            self.play(p.animate.move_to(b), run_time=run_time, rate_func=smooth)
            self.play(Flash(b, color=color, flash_radius=0.3, line_length=0.15), FadeOut(p), run_time=0.3)

        with self.vo(N.DNS[3]):
            self.play(FadeOut(VGroup(directory, servers_hint), scale=0.9), FadeIn(banner), run_time=0.9)
            self.at("local")
            self.play(FadeIn(computer, shift=UP * 0.2), run_time=0.7)
            self.play(FadeIn(local_cache, shift=DOWN * 0.1), run_time=0.5)
            self.play(Indicate(local_cache, color=T.RED), local_cache[0].animate.set_stroke(T.RED), run_time=0.8)
            self.at("resolver")
            l1 = link(computer, resolver, T.CYAN)
            self.play(FadeIn(resolver, shift=LEFT * 0.2), Create(l1), run_time=0.8)
            bounce(computer.body, resolver, T.AMBER)

        with self.vo(N.DNS[4]):
            self.play(Indicate(resolver, color=T.CYAN, scale_factor=1.05), run_time=0.8)
            self.at("root")
            l2 = link(resolver, root)
            self.play(FadeIn(root, shift=LEFT * 0.2), Create(l2), run_time=0.8)
            bounce(resolver, root, T.AMBER)
            ref1 = label_box("Ask the .com servers", color=T.PURPLE, size=T.TINY + 2).next_to(root, UP, buff=0.12)
            ref1.shift(LEFT * 0.4)
            self.play(FadeIn(ref1, shift=DOWN * 0.1), run_time=0.5)
            bounce(root, resolver, T.PURPLE, run_time=0.8)
            self.at("tld")
            l3 = link(resolver, tld)
            self.play(FadeIn(tld, shift=LEFT * 0.2), GrowArrow(hier[0]), Create(l3), FadeOut(ref1), run_time=0.8)
            bounce(resolver, tld, T.AMBER)

        with self.vo(N.DNS[5]):
            ref2 = label_box("Ask google.com's nameservers", color=T.PURPLE, size=T.TINY + 2)
            ref2.next_to(tld, UP, buff=0.1).shift(LEFT * 0.4)
            self.play(FadeIn(ref2, shift=DOWN * 0.1), run_time=0.5)
            bounce(tld, resolver, T.PURPLE, run_time=0.8)
            self.at("auth")
            l4 = link(resolver, auth)
            self.play(FadeIn(auth, shift=LEFT * 0.2), GrowArrow(hier[1]), Create(l4), FadeOut(ref2), run_time=0.8)
            bounce(resolver, auth, T.AMBER)
            self.at("record")
            self.play(GrowArrow(hier[2]), FadeIn(rec_box), FadeIn(rec_title), run_time=0.7)

        with self.vo(N.DNS[6]):
            self.at("a")
            self.play(Write(rec_a), run_time=1.0)
            self.play(Circumscribe(rec_a[2], color=T.CYAN), run_time=1.0)
            self.at("aaaa")
            self.play(rec_aaaa.animate.set_opacity(1), run_time=0.8)
            self.play(FadeIn(illus, shift=UP * 0.1), run_time=0.6)

        # ── The answer returns, gets cached, and expires ────────────────
        res_cache = label_box("Resolver cache", color=T.DIM, size=T.TINY + 2).next_to(resolver, DOWN, buff=0.35)
        ttl_lbl = text("TTL", T.SMALL, color=T.AMBER, weight="BOLD")
        ttl_val = ValueTracker(300)
        ttl_num = mono("300", T.HEADING, color=T.AMBER)
        ttl_unit = text("seconds left", T.SMALL, color=T.MUTED)
        ttl = VGroup(ttl_lbl, ttl_num, ttl_unit).arrange(RIGHT, buff=0.2).next_to(res_cache, DOWN, buff=0.3)
        with self.vo(N.DNS[7]):
            self.at("return")
            ans = rec_a[2].copy()
            self.play(ans.animate.scale(0.9).next_to(auth, LEFT, buff=0.2), run_time=0.6)
            self.play(ans.animate.next_to(resolver, UP, buff=0.15), l4.animate.set_stroke(T.GREEN, opacity=1),
                      run_time=0.9)
            self.play(ans.animate.next_to(computer.body, UP, buff=0.15).shift(RIGHT * 0.2), l1.animate.set_stroke(T.GREEN),
                      FadeOut(local_cache), run_time=0.9)
            self.at("cache")
            stored = rec_a[2].copy().scale(0.75)
            self.play(FadeIn(res_cache, shift=UP * 0.1), run_time=0.5)
            self.play(stored.animate.next_to(res_cache, RIGHT, buff=0.15), res_cache[0].animate.set_stroke(T.GREEN),
                      run_time=0.7)
            self.at("ttl")
            self.play(FadeIn(ttl, shift=UP * 0.1), run_time=0.5)
            live = counter(ttl_val, size=T.HEADING, color=T.AMBER)
            live.add_updater(lambda m: m.move_to(ttl_num))
            self.remove(ttl_num)
            self.add(live)
            self.play(ttl_val.animate.set_value(0), run_time=2.6, rate_func=linear)
            live.clear_updaters()
            expired = text("expired: ask again", T.SMALL, color=T.RED).move_to(ttl_unit, aligned_edge=LEFT)
            self.play(FadeOut(stored), res_cache[0].animate.set_stroke(T.DIM), Transform(ttl_unit, expired),
                      run_time=0.6)

        # ── Most lookups are short; then the IP becomes a destination ───
        dest = ip_destination()
        with self.vo(N.DNS[8]):
            self.play(VGroup(root, tld, auth, hier, l2, l3).animate.set_opacity(0.25),
                      run_time=1.0)
            short = label_box("Usually: a cache answers in milliseconds", color=T.GREEN, size=T.SMALL)
            short.next_to(banner, DOWN, buff=0.3).shift(LEFT * 2.6)
            self.play(FadeIn(short, shift=DOWN * 0.1), Indicate(resolver, color=T.GREEN), run_time=1.0)
            self.at("destination")
            keep = ans
            others = self.others(keep)
            self.play(*[FadeOut(m) for m in others], ReplacementTransform(keep, dest), run_time=1.4)
