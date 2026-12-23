"""Animated neural network builders."""
import random

from components.base import *


class NeuralNet(VGroup):
    """Layered network. self.layers is a list of VGroups of Dots,
    self.edges is a list of VGroups of Lines per layer gap."""

    def __init__(self, sizes, width=9.0, height=4.5, node_r=0.13,
                 node_color=CYAN, edge_color=BLUE, edge_opacity=0.35,
                 max_edges_per_gap=120, **kw):
        super().__init__(**kw)
        random.seed(7)
        self.layers = []
        xs = [(-width / 2 + i * width / (len(sizes) - 1))
              for i in range(len(sizes))]
        for x, n in zip(xs, sizes):
            layer = VGroup()
            for j in range(n):
                y = 0 if n == 1 else height / 2 - j * height / (n - 1)
                layer.add(Dot([x, y, 0], radius=node_r, color=node_color))
            self.layers.append(layer)
        self.edges = []
        for a, b in zip(self.layers[:-1], self.layers[1:]):
            pairs = [(p, q) for p in a for q in b]
            if len(pairs) > max_edges_per_gap:
                pairs = random.sample(pairs, max_edges_per_gap)
            gap = VGroup(*[Line(p.get_center(), q.get_center(),
                                stroke_width=1, stroke_color=edge_color,
                                stroke_opacity=edge_opacity)
                           for p, q in pairs])
            self.edges.append(gap)
        for g in self.edges:
            self.add(g)
        for l in self.layers:
            self.add(l)


def pulse_forward(net, color=NV_GREEN, per_layer=0.5):
    """Return list of animations lighting layers left to right."""
    anims = []
    for i, layer in enumerate(net.layers):
        anims.append(layer.animate(run_time=per_layer).set_color(color))
    return anims


def starfield(n=220, seed=3, spread=(7.0, 3.8), color=CYAN):
    """Scatter of small dots used as the 'thousands of nodes' opening."""
    random.seed(seed)
    dots = VGroup()
    for _ in range(n):
        dots.add(Dot([random.uniform(-spread[0], spread[0]),
                      random.uniform(-spread[1], spread[1]), 0],
                     radius=random.choice([0.02, 0.03, 0.04]),
                     color=random.choice([color, BLUE, NV_GREEN, WHITE])))
    return dots


def proximity_edges(dots, max_dist=1.1, limit=260):
    lines = VGroup()
    pts = [d.get_center() for d in dots]
    for i in range(len(pts)):
        for j in range(i + 1, min(len(pts), i + 12)):
            if np.linalg.norm(pts[i] - pts[j]) < max_dist:
                lines.add(Line(pts[i], pts[j], stroke_width=0.8,
                               stroke_color=BLUE, stroke_opacity=0.4))
                if len(lines) >= limit:
                    return lines
    return lines
