"""Shared start/end states so each chapter opens exactly where the last one ended.

Scenes are rendered separately and joined with hard cuts. When the last frame
of chapter N equals the first frame of chapter N+1, the cut is invisible and
the film reads as one continuous journey.
"""

from manim import DOWN, LEFT, ORIGIN, RIGHT, UP, VGroup

import theme as T
from components.core import glow, mono, text
from components.network import Computer
from components.servers import ServerRack


def hostname_hero():
    """End of ch2 / start of ch3."""
    return mono("google.com", 84, color=T.PURPLE).move_to(ORIGIN)


def ip_destination():
    """End of ch3 / start of ch4: the resolved IP, centred."""
    ip = mono("142.250.x.x", 60, color=T.CYAN).move_to(ORIGIN)
    return ip


def endpoints():
    """End of ch4 / start of ch5 and ch6: client left, server right."""
    client = Computer("CLIENT", color=T.CYAN, scale=1.1).move_to(LEFT * 5.0 + DOWN * 0.1)
    server = ServerRack(units=6, color=T.AMBER, width=1.5, label="SERVER")
    server.label.set_color(T.AMBER)
    server.move_to(RIGHT * 5.0 + DOWN * 0.1)
    return client, server


def secure_tunnel(client, server):
    """End of ch5 / start of ch6: glowing tube between the endpoints, padlock on top."""
    from manim import RoundedRectangle
    from components.core import padlock
    a = client.monitor.get_right() + RIGHT * 0.25
    b = server.shell.get_left() + LEFT * 0.25
    tube = RoundedRectangle(corner_radius=0.35, width=b[0] - a[0], height=0.7, stroke_color=T.GREEN,
                            stroke_width=2.5, fill_color=T.GREEN, fill_opacity=0.07)
    tube.move_to([(a[0] + b[0]) / 2, client.monitor.get_y(), 0])
    halo = glow(tube, T.GREEN, layers=4, max_width=26, opacity=0.18)
    lock = padlock(T.GREEN, 0.55).next_to(tube, UP, buff=0.2)
    return VGroup(halo, tube), lock




def html_panel():
    """End of ch8 / start of ch9: the HTML document, centred."""
    from components.diagrams import CodePanel
    W, A, C, M = T.WHITE, T.AMBER, T.CYAN, T.MUTED
    lines = [
        [("<div>", A)],
        [("  <h1>", A), ("Hello World", W), ("</h1>", A)],
        [("  <p>", A), ("Welcome to Google.", W), ("</p>", A)],
        [("</div>", A)],
    ]
    return CodePanel(lines, title="index.html", size=T.BODY, color=T.AMBER, line_buff=0.3).move_to(ORIGIN)


def hero_rack():
    """End of ch6 / start of ch7: one rack filling the frame centre."""
    rack = ServerRack(units=6, color=T.AMBER, width=1.5)
    return rack.scale(2.4).move_to(ORIGIN)
