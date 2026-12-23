"""
Shared look, helpers and the narration engine for every scene.

The core idea: `self.narrate(text, step1, step2, ...)` opens ONE voiceover
block and spreads the animation steps across the real audio duration
(tracker.duration). Visuals can never finish long before the voice, and
manim-voiceover holds the last frame until the sentence ends.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from PIL import Image
from manim import *
from manim_voiceover import VoiceoverScene

from services.edge_tts_service import EdgeTTSService


# ----------------------------------------------------------------------
# Compatibility: Manim 0.22.0 + Pillow 12
# Manim 0.22.0 builds its image canvas with
#     Image.fromarray(np.zeros((h, w)), mode="RGBA")
# which Pillow 12 rejects ("Invalid mode for data type"), crashing every
# scene that shows an ImageMobject. Manim 0.22.1 fixed it. This shim makes
# the old call produce the same blank RGBA canvas on any version.
# ----------------------------------------------------------------------
def _patch_manim_image_canvas():
    import types
    import manim.camera.camera as _cam
    from PIL import Image as _PILImage

    if isinstance(getattr(_cam, "Image", None), types.ModuleType) and getattr(_cam.Image, "_ai_video_shim", False):
        return

    class _ImageProxy(types.ModuleType):
        _ai_video_shim = True

        def __getattr__(self, name):
            return getattr(_PILImage, name)

        @staticmethod
        def fromarray(obj, mode=None, *args, **kwargs):
            try:
                return _PILImage.fromarray(obj, mode, *args, **kwargs) if mode else _PILImage.fromarray(obj, *args, **kwargs)
            except (ValueError, TypeError):
                arr = np.asarray(obj)
                if mode == "RGBA" and arr.ndim == 2 and not arr.any():
                    return _PILImage.new("RGBA", (arr.shape[1], arr.shape[0]), (0, 0, 0, 0))
                raise

    _cam.Image = _ImageProxy("PIL.Image")


_patch_manim_image_canvas()

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
META = json.loads((ASSETS / "meta.json").read_text())

# ---------------------------------------------------------------- palette
BG = "#05070F"
NAVY = "#0B1430"
PANEL = "#0E1A3A"
CYAN = "#22D3EE"
BLUE = "#3B82F6"
VIOLET = "#8B5CF6"
PINK = "#F472B6"
MINT = "#34D399"
AMBER = "#FBBF24"
CORAL = "#F87171"
INK = "#E6EDF7"
MUTED = "#7C8DB5"

FONT = "Sans"    # any installed font works, e.g. "Inter", "Montserrat", "Segoe UI"
MONO = "Monospace"

VOICE = dict(voice="en-US-GuyNeural", rate="+5%", volume="+0%")


# ======================================================================
# Base scene
# ======================================================================
class W:
    """Weighted step for narrate(): W(2, [anims]) takes twice the time."""

    def __init__(self, weight, anims):
        self.weight = weight
        self.anims = anims


class BaseScene(VoiceoverScene, MovingCameraScene):
    backdrop_on = True

    def setup(self):
        super().setup()
        self.camera.background_color = BG
        self.set_speech_service(EdgeTTSService(**VOICE))
        if self.backdrop_on:
            self.backdrop = dot_backdrop()
            self.add(self.backdrop)
        else:
            self.backdrop = VGroup()

    # -------------------------------------------------------- narration
    def narrate(self, text, *steps, fill=0.92, min_rt=0.35):
        """Speak `text` while playing each step in order, sized to the audio."""
        with self.voiceover(text=text) as tracker:
            if not steps:
                return tracker
            weights = [s.weight if isinstance(s, W) else 1 for s in steps]
            unit = tracker.duration * fill / sum(weights)
            for s, w in zip(steps, weights):
                anims = s.anims if isinstance(s, W) else s
                if callable(anims):
                    anims = anims()
                if anims is None:
                    continue
                if not isinstance(anims, (list, tuple)):
                    anims = [anims]
                if len(anims) == 0:
                    self.wait(max(min_rt, unit * w))
                    continue
                self.play(*anims, run_time=max(min_rt, unit * w))
        return tracker

    def beat(self, t=0.6):
        """Short breathing pause between big ideas."""
        self.wait(t)

    def wipe(self, run_time=0.8, keep=()):
        """Fade everything except the backdrop (and anything in keep)."""
        mobs = [m for m in self.mobjects if m is not self.backdrop and m not in keep]
        for m in mobs:
            m.clear_updaters()
            for sub in m.get_family():
                sub.clear_updaters()
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=run_time)

    def reset_camera(self, run_time=1.0):
        self.play(self.camera.frame.animate.set(width=config.frame_width).move_to(ORIGIN),
                  run_time=run_time)


# ======================================================================
# Typography & chips
# ======================================================================
def T(text, size=34, color=INK, weight=NORMAL, **kw):
    return Text(text, font=FONT, font_size=size, color=color, weight=weight, **kw)


def chip(text, color=CYAN, size=24, fill_opacity=0.16, pad=0.18):
    label = T(text, size=size, color=color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.12, width=label.width + 2 * pad,
                           height=label.height + 1.6 * pad, stroke_color=color,
                           stroke_width=2, fill_color=color, fill_opacity=fill_opacity)
    return VGroup(box, label.move_to(box))


def stage(text, color=CYAN, width=3.2, height=0.9, size=24):
    box = RoundedRectangle(corner_radius=0.18, width=width, height=height,
                           stroke_color=color, stroke_width=2.5,
                           fill_color=PANEL, fill_opacity=0.92)
    glow = box.copy().set_stroke(color, width=12, opacity=0.18).set_fill(opacity=0)
    label = T(text, size=size, color=INK, weight=BOLD)
    if label.width > width - 0.3:
        label.scale_to_fit_width(width - 0.3)
    return VGroup(glow, box, label.move_to(box))


def section_tag(num, title, color=CYAN):
    n = T(f"{num:02d}", size=22, color=color, weight=BOLD)
    t = T(title.upper(), size=22, color=MUTED, weight=BOLD)
    g = VGroup(n, t).arrange(RIGHT, buff=0.25)
    line = Line(LEFT, RIGHT, color=color, stroke_width=2).set_width(g.width).next_to(g, DOWN, buff=0.08)
    return VGroup(g, line).to_corner(UL, buff=0.45)


def title_card(num, title, subtitle=None, color=CYAN):
    n = T(f"PART {num}", size=26, color=color, weight=BOLD)
    t = T(title, size=56, color=INK, weight=BOLD)
    if t.width > config.frame_width - 1.6:
        t.scale_to_fit_width(config.frame_width - 1.6)
    parts = [n, t]
    if subtitle:
        parts.append(T(subtitle, size=28, color=MUTED))
    g = VGroup(*parts).arrange(DOWN, buff=0.3)
    bar = Line(LEFT * 1.2, RIGHT * 1.2, color=color, stroke_width=4).next_to(g, DOWN, buff=0.35)
    return VGroup(g, bar)


def formula(tex, color=INK, size=48):
    return MathTex(tex, color=color, font_size=size)


def code_panel(code, size=22, title=None):
    c = Code(code_string=code.strip("\n"), language="python", background="window",
             formatter_style="monokai", add_line_numbers=False,
             paragraph_config={"font": MONO, "font_size": size})
    if c.width > config.frame_width - 1.6:
        c.scale_to_fit_width(config.frame_width - 1.6)
    if c.height > 6.6:
        c.scale_to_fit_height(6.6)
    if title:
        tag = chip(title, AMBER, size=20).next_to(c, UP, buff=0.15, aligned_edge=LEFT)
        return VGroup(c, tag)
    return c


# ======================================================================
# Photos and coordinates
# ======================================================================
def photo(name, height=4.6, frame_color=CYAN):
    img = ImageMobject(str(ASSETS / name))
    img.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear"])
    img.height = height
    frame = RoundedRectangle(corner_radius=0.08, width=img.width + 0.08,
                             height=img.height + 0.08, stroke_color=frame_color,
                             stroke_width=2.5, stroke_opacity=0.8)
    g = Group(img, frame)
    g.img = img
    g.frame = frame
    return g


def ipt(ph, u, v):
    """Normalized image coords (0..1, origin top-left) -> scene point."""
    img = ph.img if hasattr(ph, "img") else ph
    ul = img.get_corner(UL)
    return ul + RIGHT * u * img.width + DOWN * v * img.height


def ibox(ph, box, color=CYAN, label=None, label_size=20, stroke=3, fill=0.08, below=False):
    x0, y0, x1, y1 = box
    a, b = ipt(ph, x0, y0), ipt(ph, x1, y1)
    rect = Rectangle(width=abs(b[0] - a[0]), height=abs(a[1] - b[1]),
                     stroke_color=color, stroke_width=stroke,
                     fill_color=color, fill_opacity=fill).move_to((a + b) / 2)
    if not label:
        return rect
    tag = chip(label, color, size=label_size, fill_opacity=0.85)
    tag[1].set_color(BG)
    tag.next_to(rect, DOWN if below else UP, buff=0.05, aligned_edge=LEFT)
    return VGroup(rect, tag)


def mask_overlay(ph, mask_name, color=CYAN, opacity=0.55):
    """Turn a grayscale mask PNG into a tinted, transparent overlay image."""
    m = np.asarray(Image.open(ASSETS / mask_name).convert("L")).astype(np.float32) / 255.0
    rgb = np.array(ManimColor(color).to_rgb()) * 255
    rgba = np.zeros((*m.shape, 4), np.uint8)
    rgba[..., :3] = rgb
    rgba[..., 3] = (m * 255 * opacity).astype(np.uint8)
    over = ImageMobject(rgba)
    over.height = ph.img.height
    over.move_to(ph.img)
    return over


def image_array(name, size=None):
    im = Image.open(ASSETS / name).convert("RGB")
    if size:
        im = im.resize(size, Image.LANCZOS)
    return np.asarray(im)


def patch_grid(name, cols=14, rows=None, cell=0.32, gap=0.03, crop=None):
    """Grid of squares colored by the mean color of each image patch."""
    arr = image_array(name)
    if crop:
        h, w, _ = arr.shape
        x0, y0, x1, y1 = crop
        arr = arr[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]
    h, w, _ = arr.shape
    rows = rows or max(1, round(cols * h / w))
    g = VGroup()
    for r in range(rows):
        for c in range(cols):
            p = arr[r * h // rows:(r + 1) * h // rows, c * w // cols:(c + 1) * w // cols]
            col = rgb_to_color(p.reshape(-1, 3).mean(0) / 255.0)
            g.add(Square(cell, stroke_width=0, fill_color=col, fill_opacity=1))
    g.arrange_in_grid(rows=rows, cols=cols, buff=gap)
    g.rows, g.cols = rows, cols
    return g


def pixel_values(name, u, v, n=6):
    """n x n block of true RGB values around normalized point (u, v)."""
    arr = image_array(name)
    h, w, _ = arr.shape
    cx, cy = int(u * w), int(v * h)
    return arr[cy:cy + n, cx:cx + n]


# ======================================================================
# Diagram building blocks
# ======================================================================
def dot_backdrop():
    dots = VGroup()
    hw, hh = config.frame_width / 2 + 0.8, config.frame_height / 2 + 0.8
    for x in np.arange(-hw, hw + 0.01, 0.8):
        for y in np.arange(-hh, hh + 0.01, 0.8):
            dots.add(Dot([x, y, 0], radius=0.012, color=BLUE).set_opacity(0.22))
    vign = Rectangle(width=30, height=20, stroke_width=0, fill_color=BG, fill_opacity=0)
    return VGroup(dots, vign)


def arrow(a, b, color=CYAN, buff=0.12, sw=3):
    start = a.get_center() if isinstance(a, Mobject) else a
    end = b.get_center() if isinstance(b, Mobject) else b
    if isinstance(a, Mobject) and isinstance(b, Mobject):
        return Arrow(a, b, buff=buff, color=color, stroke_width=sw,
                     max_tip_length_to_length_ratio=0.18)
    return Arrow(start, end, buff=buff, color=color, stroke_width=sw,
                 max_tip_length_to_length_ratio=0.18)


def flow_chain(labels, colors=None, direction=RIGHT, width=2.4, height=0.8, buff=0.55, size=22):
    colors = colors or [CYAN, BLUE, VIOLET, PINK, MINT, AMBER, CYAN]
    boxes = VGroup(*[stage(l, colors[i % len(colors)], width, height, size) for i, l in enumerate(labels)])
    boxes.arrange(direction, buff=buff)
    arrows = VGroup(*[arrow(boxes[i], boxes[i + 1], colors[i % len(colors)]) for i in range(len(boxes) - 1)])
    return boxes, arrows


def pulses(path_mobs, color=CYAN, run_time=1.2, radius=0.07):
    """Glowing dots travelling along a list of arrows/paths (data flow)."""
    anims = []
    for p in path_mobs:
        d = Dot(radius=radius, color=color)
        line = Line(p.get_start(), p.get_end())
        anims.append(Succession(MoveAlongPath(d, line, rate_func=linear),
                                FadeOut(d, run_time=0.01)))
    return LaggedStart(*anims, lag_ratio=0.35)


def neural_net(sizes=(4, 6, 6, 3), width=6, height=3.4, colors=None, r=0.13):
    colors = colors or [CYAN, BLUE, VIOLET, PINK, MINT]
    layers = VGroup()
    for i, n in enumerate(sizes):
        col = VGroup(*[Circle(r, stroke_color=colors[i % len(colors)], stroke_width=2.5,
                              fill_color=colors[i % len(colors)], fill_opacity=0.25) for _ in range(n)])
        col.arrange(DOWN, buff=(height - n * 2 * r) / max(n - 1, 1))
        layers.add(col)
    layers.arrange(RIGHT, buff=(width - len(sizes) * 2 * r) / max(len(sizes) - 1, 1))
    edges = VGroup()
    for a, b in zip(layers[:-1], layers[1:]):
        for n1 in a:
            for n2 in b:
                edges.add(Line(n1.get_right(), n2.get_left(), stroke_width=0.8,
                               color=BLUE, stroke_opacity=0.35))
    net = VGroup(edges, layers)
    net.layers, net.edges = layers, edges
    return net


def fire_net(net, color=CYAN):
    """Light up layers left to right."""
    return Succession(*[
        AnimationGroup(*[n.animate.set_fill(color, opacity=0.9) for n in layer], lag_ratio=0.05)
        for layer in net.layers
    ])


def number_matrix(values, size=20, color=INK, cell=0.62):
    g = VGroup()
    for row in values:
        for v in row:
            g.add(T(str(int(v)), size=size, color=color))
    rows, cols = len(values), len(values[0])
    g.arrange_in_grid(rows=rows, cols=cols, buff=0.12)
    for m in g:
        m.set_width(min(m.width, cell))
    br_l = Line(UP, DOWN, color=MUTED).set_height(g.height + 0.3).next_to(g, LEFT, buff=0.15)
    br_r = br_l.copy().next_to(g, RIGHT, buff=0.15)
    return VGroup(g, br_l, br_r)


def chat_window(width=6.0, height=4.4, title="AI Assistant"):
    win = RoundedRectangle(corner_radius=0.22, width=width, height=height,
                           stroke_color=BLUE, stroke_width=2, fill_color=NAVY, fill_opacity=0.95)
    bar = Rectangle(width=width - 0.06, height=0.45, stroke_width=0,
                    fill_color=PANEL, fill_opacity=1).align_to(win, UP).shift(DOWN * 0.03)
    dots = VGroup(*[Dot(radius=0.06, color=c) for c in (CORAL, AMBER, MINT)]).arrange(RIGHT, buff=0.12)
    dots.move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.25)
    t = T(title, size=18, color=MUTED).move_to(bar)
    return VGroup(win, bar, dots, t)


def bubble(text, color=BLUE, width=5.0, size=22, align=LEFT, text_color=INK):
    para = Paragraph(*wrap(text, int(width * 6.8 * 22 / size)), font=FONT, font_size=size,
                     color=text_color, line_spacing=0.8, alignment="left")
    box = RoundedRectangle(corner_radius=0.18, width=para.width + 0.45, height=para.height + 0.35,
                           stroke_color=color, stroke_width=2, fill_color=color, fill_opacity=0.18)
    return VGroup(box, para.move_to(box))


def wrap(text, n):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        if len(cur) + len(w_) + 1 > n and cur:
            lines.append(cur)
            cur = w_
        else:
            cur = (cur + " " + w_).strip()
    if cur:
        lines.append(cur)
    return lines


def checklist(items, color=MINT, size=28, icon="✓", buff=0.35):
    rows = VGroup()
    for it in items:
        mark = T(icon, size=size, color=color, weight=BOLD)
        txt = T(it, size=size)
        rows.add(VGroup(mark, txt).arrange(RIGHT, buff=0.25))
    rows.arrange(DOWN, aligned_edge=LEFT, buff=buff)
    return rows


def vector_bar(values, color=CYAN, w=0.18, hmax=1.0):
    bars = VGroup(*[Rectangle(width=w, height=max(0.04, abs(v) * hmax), stroke_width=0,
                              fill_color=color if v >= 0 else PINK, fill_opacity=0.85)
                    for v in values])
    bars.arrange(RIGHT, buff=0.03, aligned_edge=DOWN)
    return bars


def token_strip(n=10, colors=None, size=0.32):
    colors = colors or [CYAN, BLUE, VIOLET]
    return VGroup(*[RoundedRectangle(corner_radius=0.05, width=size, height=size,
                                     stroke_color=colors[i % len(colors)], stroke_width=2,
                                     fill_color=colors[i % len(colors)], fill_opacity=0.35)
                    for i in range(n)]).arrange(RIGHT, buff=0.06)
