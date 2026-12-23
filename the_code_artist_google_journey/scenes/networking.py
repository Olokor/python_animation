"""Chapter 4 — Your Request Enters the Internet."""

from manim import *  # noqa: F401,F403

import narration as N
import theme as T
from components.core import fit_width, glow_dot, label_box, mono, panel, text
from components.globe import Globe
from components.handoff import endpoints, ip_destination
from components.network import Computer, ConnectionLine, NetworkPacket, Router
from components.servers import ServerRack
from scenes.base import CodeArtist3DScene

USER_LL = (6.5, 3.4)        # illustrative viewer location
DEST_LL = (48.0, 9.0)       # illustrative infrastructure location, not a specific facility

NODES = {
    "R0": (-3.9, -0.5), "R1": (-2.1, 0.7), "R2": (-2.1, -1.7),
    "R3": (0.3, 1.5), "R4": (0.4, -0.5), "R5": (0.2, -2.4),
    "R6": (2.8, 0.7), "R7": (2.8, -1.7),
}
EDGES = [("C", "R0"), ("R0", "R1"), ("R0", "R2"), ("R1", "R3"), ("R1", "R4"), ("R2", "R4"), ("R2", "R5"),
         ("R3", "R6"), ("R4", "R6"), ("R4", "R7"), ("R5", "R7"), ("R6", "S"), ("R7", "S")]
BGP_EDGES = {("R1", "R3"), ("R1", "R4"), ("R2", "R4"), ("R2", "R5"), ("R3", "R6"), ("R4", "R6"), ("R4", "R7"), ("R5", "R7")}
ROUTES = {
    1: ["C", "R0", "R1", "R3", "R6", "S"],
    2: ["C", "R0", "R2", "R5", "R7", "S"],
    3: ["C", "R0", "R1", "R4", "R7", "S"],
    4: ["C", "R0", "R2", "R4", "R6", "S"],
}
PACKET_COLORS = {1: T.CYAN, 2: T.BLUE, 3: T.PURPLE, 4: T.GREEN}


class InternetRouting(CodeArtist3DScene):
    chapter_number = 4
    chapter_title = "Your request enters the internet"

    def construct(self):
        ip = ip_destination()
        self.add_fixed_in_frame_mobjects(ip)

        # ── The globe ───────────────────────────────────────────────────
        globe = Globe(radius=2.7)
        you = Dot(globe.point(*USER_LL), radius=0.08, color=T.CYAN)
        dest = Dot(globe.point(*DEST_LL), radius=0.08, color=T.AMBER)
        route = globe.arc(USER_LL, DEST_LL, color=T.CYAN, height=0.25)
        you_lbl = text("YOU", T.SMALL, color=T.CYAN, weight="BOLD")
        dest_lbl = mono("142.250.x.x", T.SMALL, color=T.AMBER)
        with self.vo(N.NETWORK[0]):
            self.play(ip.animate.scale(0.55).to_edge(UP, buff=0.9), self.show_tag(), run_time=1.0)
            self.at("globe")
            self.move_camera(phi=68 * DEGREES, theta=-80 * DEGREES, run_time=0.01)
            self.play(Create(globe.grid_lines, lag_ratio=0.02), run_time=1.6)
            self.play(FadeIn(globe.land, lag_ratio=0.002), run_time=1.2)
            self.move_camera(theta=6 * DEGREES, run_time=2.4, added_anims=[FadeIn(you, scale=2), FadeIn(dest, scale=2)])
            you_lbl.next_to(you, LEFT, buff=0.15)
            dest_lbl.next_to(dest, UP, buff=0.15)
            self.add_fixed_orientation_mobjects(you_lbl, dest_lbl)
            self.play(FadeIn(you_lbl), FadeIn(dest_lbl), Create(route), FadeOut(ip), run_time=1.0)

        # ── A network of networks ───────────────────────────────────────
        hubs = [(40, -100), (52, 0), (35, 135), (-15, -50), (1, 104), (-30, 145), (30, 75), (-25, 25), (60, 90), (20, -100)]
        web = VGroup()
        colors = [T.BLUE, T.PURPLE, T.CYAN]
        for i in range(len(hubs)):
            for j in (i + 1, i + 3):
                if j < len(hubs):
                    web.add(globe.arc(hubs[i], hubs[j], color=colors[(i + j) % 3], height=0.18, width=1.6))
        nets_lbl = text("A network of networks", T.HEADING, color=T.WHITE, weight="BOLD").to_edge(DOWN, buff=0.7)
        self.add_fixed_in_frame_mobjects(nets_lbl)
        self.remove(nets_lbl)
        with self.vo(N.NETWORK[1]):
            self.begin_ambient_camera_rotation(rate=0.06)
            self.at("networks")
            self.play(LaggedStart(*[Create(a) for a in web], lag_ratio=0.08), run_time=3.0)
            self.play(FadeIn(nets_lbl, shift=UP * 0.2), run_time=0.8)
            self.wait(1.0)
            self.stop_ambient_camera_rotation()

        # ── Back to 2D: the request splits into packets ─────────────────
        request = VGroup(panel(3.2, 1.3, color=T.AMBER, radius=0.15, stroke=3),
                         text("YOUR REQUEST", T.BODY, color=T.AMBER, weight="BOLD"))
        request[1].move_to(request[0])
        packets = VGroup(*[NetworkPacket(i, color=PACKET_COLORS[i]).scale(1.8) for i in range(1, 5)])
        packets.arrange(RIGHT, buff=0.6)
        analogy = text("Like one big delivery shipped as smaller labelled parcels", T.LABEL, color=T.MUTED)
        analogy.to_edge(DOWN, buff=0.9)
        with self.vo(N.NETWORK[2]):
            fade3d = [FadeOut(globe), FadeOut(you), FadeOut(dest), FadeOut(route), FadeOut(web),
                      FadeOut(you_lbl), FadeOut(dest_lbl), FadeOut(nets_lbl)]
            self.move_camera(phi=0, theta=-90 * DEGREES, run_time=1.6, added_anims=fade3d)
            self.play(FadeIn(request, scale=0.9), run_time=0.6)
            self.at("split")
            self.play(ReplacementTransform(VGroup(request.copy()), packets), FadeOut(request), run_time=1.2)
            self.play(LaggedStart(*[p.animate.shift(UP * 0.25) for p in packets], lag_ratio=0.15),
                      FadeIn(analogy, shift=UP * 0.1), run_time=0.9)

        # ── The header is a shipping label ──────────────────────────────
        card = NetworkPacket(1, "203.0.113.7", "142.250.x.x", color=T.CYAN, detailed=True).scale(1.9)
        card.move_to(UP * 0.2)
        notes = VGroup(
            text("which packet, and its place in the order", T.SMALL, color=T.MUTED),
            text("source address: where it came from", T.SMALL, color=T.MUTED),
            text("destination address: where it's going", T.SMALL, color=T.MUTED),
        )
        for n, row in zip(notes, card.rows):
            n.next_to(card, RIGHT, buff=0.5).match_y(row)
        doc_ip = text("203.0.113.7 is a documentation example address", T.TINY, color=T.DIM).to_edge(DOWN, buff=0.35)
        group_card = VGroup(card, notes)
        with self.vo(N.NETWORK[3]):
            self.at("header")
            self.play(FadeOut(analogy), FadeOut(packets[1:]),
                      ReplacementTransform(packets[0].copy(), card), run_time=1.1)
            self.play(group_card.animate.shift(LEFT * 2.2), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(n, shift=LEFT * 0.2) for n in notes], lag_ratio=0.35),
                      FadeIn(doc_ip), run_time=1.6)

        # ── Topology ────────────────────────────────────────────────────
        computer = Computer("YOU", color=T.CYAN, scale=0.62).move_to([-5.9, -0.4, 0])
        server = ServerRack(units=5, color=T.AMBER, width=1.1, label="142.250.x.x").move_to([5.5, -0.4, 0])
        server.label.set_color(T.AMBER)
        routers = {k: Router(color=T.BLUE, radius=0.32).move_to([*v, 0]) for k, v in NODES.items()}
        anchor = {"C": computer.body.get_right(), "S": server.shell.get_left()}
        anchor.update({k: r.center_point for k, r in routers.items()})
        links = VGroup()
        link_of = {}
        for a, b in EDGES:
            ln = ConnectionLine(anchor[a], anchor[b], color=T.DIM, width=2, glow_on=False)
            links.add(ln)
            link_of[(a, b)] = ln
        regions = VGroup(
            RoundedRectangle(corner_radius=0.3, width=3.2, height=4.4, stroke_color=T.CYAN, stroke_width=1.5,
                             fill_opacity=0).move_to([-3.0, -0.5, 0]),
            RoundedRectangle(corner_radius=0.3, width=2.0, height=5.2, stroke_color=T.PURPLE, stroke_width=1.5,
                             fill_opacity=0).move_to([0.3, -0.45, 0]),
            RoundedRectangle(corner_radius=0.3, width=4.4, height=4.4, stroke_color=T.AMBER, stroke_width=1.5,
                             fill_opacity=0).move_to([3.95, -0.5, 0]),
        )
        for r in regions:
            r.set_stroke(opacity=0.5)
        region_lbls = VGroup(
            text("Your ISP", T.SMALL, color=T.CYAN), text("Transit networks", T.SMALL, color=T.PURPLE),
            text("Destination network", T.SMALL, color=T.AMBER),
        )
        for lbl, reg in zip(region_lbls, regions):
            lbl.next_to(reg, UP, buff=0.12)
        home_lbl = text("Home router", T.TINY, color=T.MUTED).next_to(routers["R0"], DOWN, buff=0.15)
        topo = VGroup(regions, region_lbls, links, *routers.values(), computer, server, home_lbl)

        hop_packet = packets[0]
        with self.vo(N.NETWORK[4]):
            self.play(FadeOut(VGroup(group_card, doc_ip)), hop_packet.animate.scale(0.55).move_to(anchor["C"]),
                      run_time=0.8)
            self.play(FadeIn(computer), FadeIn(server), Create(links, lag_ratio=0.05),
                      LaggedStart(*[GrowFromCenter(r) for r in routers.values()], lag_ratio=0.08), run_time=1.8)
            self.play(LaggedStart(*[Create(r) for r in regions], lag_ratio=0.2), FadeIn(region_lbls), run_time=1.2)
            self.at("home")
            self.play(hop_packet.animate.move_to(anchor["R0"]), FadeIn(home_lbl), run_time=0.7)
            self.play(Indicate(routers["R0"], color=T.CYAN), run_time=0.5)
            self.play(hop_packet.animate.move_to(anchor["R1"]), run_time=0.7)
            self.at("hop")
            for k in ("R3", "R6"):
                self.play(Indicate(routers[k], color=T.CYAN, scale_factor=1.25), hop_packet.animate.move_to(anchor[k]),
                          run_time=0.8)

        # ── Routing tables and BGP ──────────────────────────────────────
        table = VGroup(
            text("ROUTING TABLE  ·  R4", T.TINY + 2, color=T.BLUE, weight="BOLD"),
            mono("142.250.0.0/15  ->  R6", T.TINY + 2, color=T.WHITE),
            mono("203.0.113.0/24  ->  R2", T.TINY + 2, color=T.WHITE),
            mono("everything else ->  R7", T.TINY + 2, color=T.MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        tbox = panel(table.width + 0.5, table.height + 0.45, color=T.BLUE, radius=0.12, stroke=2)
        table.move_to(tbox)
        rt = VGroup(tbox, table).next_to(routers["R4"], DOWN, buff=0.35).shift(RIGHT * 1.0)
        bgp_lbls = VGroup()
        for a, b in [("R1", "R3"), ("R4", "R7")]:
            mid = (anchor[a] + anchor[b]) / 2
            bgp_lbls.add(label_box("BGP", color=T.PURPLE, size=T.TINY).move_to(mid))
        with self.vo(N.NETWORK[5]):
            self.play(FadeOut(hop_packet), run_time=0.3)
            self.move_camera(zoom=1.45, frame_center=routers["R4"].get_center() + DOWN * 0.8, run_time=1.4)
            self.play(Indicate(routers["R4"], color=T.BLUE, scale_factor=1.2), FadeIn(rt, shift=UP * 0.2), run_time=0.9)
            self.play(Circumscribe(table[1], color=T.CYAN), link_of[("R4", "R6")].line.animate.set_stroke(T.CYAN, 4),
                      run_time=1.2)
            self.move_camera(zoom=1.0, frame_center=ORIGIN, run_time=1.4)
            self.play(*[link_of[e].line.animate.set_stroke(T.PURPLE, 2.5) for e in BGP_EDGES],
                      FadeIn(bgp_lbls, scale=0.8), run_time=1.0)

        # ── Packets diverge, arrive out of order, get reassembled ───────
        runners = {i: NetworkPacket(i, color=PACKET_COLORS[i]).scale(1.3) for i in ROUTES}
        times = {1: 3.2, 2: 2.4, 3: 2.0, 4: 2.8}  # different paths, different travel times
        arrived = VGroup(*[runners[i] for i in (3, 2, 4, 1)])
        with self.vo(N.NETWORK[6]):
            self.play(FadeOut(rt), FadeOut(bgp_lbls),
                      *[link_of[e].line.animate.set_stroke(T.DIM, 2) for e in link_of], run_time=0.6)
            self.at("diverge")
            moves = []
            for i, route in ROUTES.items():
                pts = [anchor[k] for k in route]
                moves.append(self.travel(runners[i], pts, run_time=times[i], rate=linear))
                for a, b in zip(route, route[1:]):
                    link_of[(a, b)].line.set_stroke(PACKET_COLORS[i], 3)
            self.add(*runners.values())
            self.play(*moves)
            stack_pos = server.get_bottom() + DOWN * 0.45
            self.play(arrived.animate.arrange(RIGHT, buff=0.15).move_to(stack_pos), run_time=0.7)
            self.at("arrive")
            ordered = VGroup(*[runners[i] for i in (1, 2, 3, 4)])
            self.play(ordered.animate.arrange(RIGHT, buff=0.15).move_to(stack_pos), run_time=1.0)
            self.play(Flash(stack_pos, color=T.GREEN, flash_radius=1.0), run_time=0.6)

        # Hand off to chapter 5: just the two endpoints remain
        client, server_end = endpoints()
        rest = VGroup(regions, region_lbls, links, *routers.values(), home_lbl, ordered)
        self.play(FadeOut(rest), FadeOut(self.tag), ReplacementTransform(computer, client),
                  ReplacementTransform(server, server_end), run_time=1.4)
