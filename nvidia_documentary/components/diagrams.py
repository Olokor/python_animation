"""Explanatory building blocks: timelines, charts, networks, meshes, pseudo-3D solids, flows."""
import numpy as np
from manim import *

from config import *
from components.base import T, panel


# ───────────────────────── moving particles ─────────────────────────
class Flow(VGroup):
    """Dots streaming along a path (pre-sampled so per-frame cost is tiny)."""

    def __init__(self, path, n=6, color=GREEN, speed=0.25, r=0.05, fade=True, samples=120):
        super().__init__()
        if isinstance(path, (list, tuple, np.ndarray)):
            self.pts = np.array(path, dtype=float)
        else:
            self.pts = np.array([path.point_from_proportion(a) for a in np.linspace(0, 1, samples)])
        seglen = np.linalg.norm(np.diff(self.pts, axis=0), axis=1)
        self.cum = np.concatenate([[0], np.cumsum(seglen)])
        self.cum /= max(self.cum[-1], 1e-9)
        self.speed, self.tt, self.n, self.fading = speed, 0.0, n, fade
        for _ in range(n):
            self.add(Dot(radius=r, color=color))
        self.place()
        self.add_updater(Flow.tick)

    def at(self, a):
        i = min(int(np.searchsorted(self.cum, a, side="right")) - 1, len(self.pts) - 2)
        i = max(i, 0)
        seg = self.cum[i + 1] - self.cum[i]
        f = 0 if seg <= 0 else (a - self.cum[i]) / seg
        return self.pts[i] * (1 - f) + self.pts[i + 1] * f

    def place(self):
        for i, d in enumerate(self.submobjects):
            a = (i / self.n + self.tt * self.speed) % 1.0
            d.move_to(self.at(a))
            if self.fading:
                d.set_opacity(float(np.clip(np.sin(PI * a) * 1.6, 0, 1)))

    def tick(self, dt):
        self.tt += dt
        self.place()


def poly(*pts):
    return [np.array(p, dtype=float) for p in pts]


def wire(pts, color=GREY_D, width=2, opacity=1.0):
    return VMobject().set_points_as_corners(poly(*pts)).set_stroke(color, width, opacity=opacity)


# ───────────────────────── timeline ─────────────────────────
class Timeline(VGroup):
    def __init__(self, y0, y1, width=11.5, y=-2.9, step=1, major=5):
        super().__init__()
        self.y0, self.y1, self.w, self.yy = y0, y1, width, y
        self.axis = Line([-width / 2, y, 0], [width / 2, y, 0]).set_stroke(GREY_D, 2.5)
        self.ticks = VGroup()
        self.years = VGroup()
        for yr in range(y0, y1 + 1, step):
            mj = yr % major == 0
            self.ticks.add(Line(UP * (0.13 if mj else 0.07), DOWN * (0.13 if mj else 0.07)
                                ).set_stroke(GREY_ if mj else GREY_D, 2).move_to([self.x(yr), y, 0]))
            if mj:
                self.years.add(T(str(yr), 14, GREY_).move_to([self.x(yr), y - 0.36, 0]))
        self.add(self.axis, self.ticks, self.years)

    def x(self, yr):
        return -self.w / 2 + self.w * (yr - self.y0) / (self.y1 - self.y0)

    def p(self, yr):
        return np.array([self.x(yr), self.yy, 0])

    def event(self, yr, text, color=GREEN, h=0.9, size=17, sub=None, ytext=None):
        d = Dot(self.p(yr), radius=0.09, color=color)
        ring = Circle(radius=0.16, stroke_color=color, stroke_width=2).move_to(d)
        stem = Line(self.p(yr) + UP * 0.16, self.p(yr) + UP * h).set_stroke(color, 2)
        yl = T(ytext or str(int(yr)), size + 3, color, BOLD)
        tl = T(text, size, WHITE_, MEDIUM)
        blk = VGroup(yl, tl)
        if sub:
            blk.add(T(sub, size - 4, GREY_))
        blk.arrange(DOWN, buff=0.07).next_to(stem, UP, buff=0.1)
        g = VGroup(d, ring, stem, blk)
        g.dot, g.stem, g.block = d, stem, blk
        return g

    def show_event(self, ev, run_time=0.8):
        return AnimationGroup(GrowFromCenter(ev[0]), Create(ev[1]), Create(ev[2]),
                              FadeIn(ev[3], shift=UP * 0.15), run_time=run_time)


# ───────────────────────── charts ─────────────────────────
class LineChart(VGroup):
    def __init__(self, xs, ys, w=6.0, h=3.0, color=GREEN, ymax=None, xlabels=(), ylabels=(),
                 area=True, width=4):
        super().__init__()
        self.xs, self.ys, self.cw, self.ch = list(xs), list(ys), w, h
        self.x0, self.x1 = min(xs), max(xs)
        self.ymax = ymax or max(ys) * 1.12
        ax = VGroup(Line([0, 0, 0], [w, 0, 0]), Line([0, 0, 0], [0, h, 0])).set_stroke(GREY_D, 2)
        grid = VGroup(*[Line([0, h * k / 4, 0], [w, h * k / 4, 0]).set_stroke(WHITE_, 1, opacity=0.07)
                        for k in range(1, 5)])
        self.axes = VGroup(grid, ax)
        pts = [self.pt(x, y) for x, y in zip(xs, ys)]
        self.path = VMobject().set_points_as_corners(pts).set_stroke(color, width)
        self.area = VMobject().set_points_as_corners(pts + [self.pt(self.x1, 0), self.pt(self.x0, 0), pts[0]])
        self.area.set_stroke(width=0).set_fill(color, 0.16 if area else 0)
        self.labels = VGroup()
        for x, s in xlabels:
            self.labels.add(T(s, 14, GREY_).move_to(self.pt(x, 0) + DOWN * 0.28))
        for y, s in ylabels:
            self.labels.add(T(s, 14, GREY_).move_to(self.pt(self.x0, y) + LEFT * 0.12, aligned_edge=RIGHT))
        self.add(self.axes, self.area, self.path, self.labels)

    def pt(self, x, y):
        o = self.get_corner(DL) if False else ORIGIN
        return np.array([self.cw * (x - self.x0) / (self.x1 - self.x0), self.ch * y / self.ymax, 0])

    def wpt(self, x, y):
        """World coordinates of a data point after the chart has been moved."""
        return self.axes[1][0].get_start() + self.pt(x, y) * (self.axes[1][0].get_length() / self.cw)

    def draw(self, run_time=2.5):
        return AnimationGroup(FadeIn(self.axes), FadeIn(self.labels),
                              Create(self.path, rate_func=linear), FadeIn(self.area),
                              run_time=run_time)


class BarChart(VGroup):
    def __init__(self, values, labels, w=6.0, h=3.0, colors=None, vmax=None, fmt="{:.0f}",
                 bar_w=0.6, size=16):
        super().__init__()
        n = len(values)
        vmax = vmax or max(values) * 1.15
        colors = colors or [GREEN] * n
        self.base = Line([0, 0, 0], [w, 0, 0]).set_stroke(GREY_D, 2)
        self.bars, self.vals, self.labs = VGroup(), VGroup(), VGroup()
        slot = w / n
        for i, (v, l) in enumerate(zip(values, labels)):
            bh = max(h * v / vmax, 0.03)
            b = RoundedRectangle(width=slot * bar_w, height=bh, corner_radius=min(0.06, bh / 2.2),
                                 fill_color=colors[i], fill_opacity=1, stroke_width=0)
            b.move_to([slot * (i + 0.5), bh / 2, 0])
            self.bars.add(b)
            self.vals.add(T(fmt.format(v), size + 2, WHITE_, BOLD).next_to(b, UP, buff=0.12) if fmt else VGroup())
            self.labs.add(T(l, size - 2, GREY_).move_to([slot * (i + 0.5), -0.28, 0]))
        self.add(self.base, self.bars, self.vals, self.labs)

    def grow(self, i, run_time=0.8):
        return AnimationGroup(GrowFromEdge(self.bars[i], DOWN), FadeIn(self.vals[i], shift=UP * 0.2),
                              FadeIn(self.labs[i]), run_time=run_time)


def count_to(mob_holder, fmt, a, b, size=60, color=WHITE_, run_time=2.0, anchor=None, scale=1.0,
             rate_func=smooth):
    """Animate a number inside mob_holder (a VGroup with one Text child)."""
    pos = mob_holder.get_center() if anchor is None else anchor

    def upd(m, al):
        v = a + (b - a) * al
        new = T(fmt(v), size, color, BOLD, font=FONT_DISPLAY).scale(scale).move_to(pos)
        m.become(VGroup(new))
    return UpdateFromAlphaFunc(mob_holder, upd, run_time=run_time, rate_func=rate_func)


# ───────────────────────── neural network ─────────────────────────
class NeuralNet(VGroup):
    def __init__(self, sizes=(4, 6, 6, 3), w=6.0, h=3.4, r=0.12, color=GREEN, edge_op=0.22):
        super().__init__()
        self.layers = []
        n = len(sizes)
        for i, s in enumerate(sizes):
            x = -w / 2 + w * i / (n - 1)
            col = VGroup(*[Circle(radius=r, stroke_color=color, stroke_width=2, fill_color=BG,
                                  fill_opacity=1).move_to([x, (j - (s - 1) / 2) * (h / max(sizes)), 0])
                           for j in range(s)])
            self.layers.append(col)
        self.edges = []
        for a, b in zip(self.layers[:-1], self.layers[1:]):
            eg = VGroup(*[Line(p.get_center(), q.get_center()).set_stroke(GREY_, 1.2, opacity=edge_op)
                          for p in a for q in b])
            self.edges.append(eg)
        self.edge_group = VGroup(*self.edges)
        self.node_group = VGroup(*self.layers)
        self.add(self.edge_group, self.node_group)

    def pulse(self, color=GREEN_L, run_time=1.6, lag=0.35):
        """Signal sweeping left to right through the layers."""
        anims = []
        for i, col in enumerate(self.layers):
            a = [Flash(nd, color=color, line_length=0.08, num_lines=6, flash_radius=0.16,
                       run_time=0.4) for nd in col[::2]]
            a += [nd.animate(rate_func=there_and_back, run_time=0.5).set_fill(color, 0.9) for nd in col]
            if i < len(self.edges):
                a += [ShowPassingFlash(self.edges[i].copy().set_stroke(color, 2, opacity=0.9),
                                       time_width=0.5, run_time=0.6)]
            anims.append(AnimationGroup(*a))
        return LaggedStart(*anims, lag_ratio=lag, run_time=run_time)


# ───────────────────────── pixels & meshes ─────────────────────────
def pixel_grid(rows, cols, cell=0.2, colorfn=None, gap=0.88, stroke=0):
    g = VGroup()
    for r in range(rows):
        for c in range(cols):
            col = colorfn(r, c) if colorfn else PANEL_L
            s = Square(cell * gap, fill_color=col, fill_opacity=1, stroke_width=stroke,
                       stroke_color=LINE)
            s.move_to([(c - (cols - 1) / 2) * cell, ((rows - 1) / 2 - r) * cell, 0])
            g.add(s)
    g.rows, g.cols, g.cell = rows, cols, cell
    return g


def sunset_color(r, c, rows, cols):
    """Procedural 'game scene' used on screens: sky gradient, sun, hills."""
    y = r / (rows - 1)
    x = c / (cols - 1)
    sky = interpolate_color(ManimColor("#2B1B4A"), ManimColor("#F08A4B"), min(1, y * 1.5))
    if (x - 0.62) ** 2 + (y - 0.52) ** 2 * 1.2 < 0.012:
        return ManimColor("#FFE9A8")
    hill = 0.7 + 0.08 * np.sin(x * 7) + 0.05 * np.sin(x * 17 + 1)
    if y > hill:
        return interpolate_color(ManimColor("#1F4A30"), ManimColor("#0E2418"), min(1, (y - hill) * 4))
    return sky


def tri_sphere(R=1.2, lat=5, lon=10, color=GREEN, fill=0.25, tilt=0.35):
    """Sphere approximated with flat triangles (front faces only)."""
    def P(i, j):
        th = PI * i / lat
        ph = TAU * j / lon
        v = np.array([np.sin(th) * np.cos(ph), np.cos(th), np.sin(th) * np.sin(ph)])
        c, s = np.cos(tilt), np.sin(tilt)
        return np.array([v[0], c * v[1] - s * v[2], s * v[1] + c * v[2]]) * R
    g = VGroup()
    light = np.array([-0.4, 0.6, 0.7]); light /= np.linalg.norm(light)
    for i in range(lat):
        for j in range(lon):
            quads = [(P(i, j), P(i + 1, j), P(i + 1, j + 1)), (P(i, j), P(i + 1, j + 1), P(i, j + 1))]
            for a, b, c in quads:
                n = np.cross(b - a, c - a)
                if np.linalg.norm(n) < 1e-6:
                    continue
                n /= np.linalg.norm(n)
                ctr = (a + b + c) / 3
                if np.dot(n, ctr) < 0:
                    n = -n
                if n[2] <= 0.02:
                    continue
                k = max(0.0, np.dot(n, light))
                t = Polygon(*[np.array([q[0], q[1], 0]) for q in (a, b, c)],
                            fill_color=interpolate_color(ManimColor("#12301A"), ManimColor(color), k),
                            fill_opacity=fill + 0.6 * k, stroke_color=color, stroke_width=1.2)
                g.add(t)
    return g


def patch_sphere(R=1.2, color=BLUE_):
    """Sphere drawn with a few smooth curved patches (NV1-style quadratic surfaces)."""
    disc = Circle(radius=R, fill_color=interpolate_color(ManimColor("#0E2236"), ManimColor(color), 0.35),
                  fill_opacity=0.9, stroke_color=color, stroke_width=2.5)
    shine = Circle(radius=R * 0.55, fill_color=WHITE_, fill_opacity=0.10, stroke_width=0
                   ).move_to([-R * 0.25, R * 0.25, 0])
    curves = VGroup(
        Ellipse(width=R * 0.9, height=2 * R).set_stroke(color, 2),
        Ellipse(width=2 * R, height=R * 0.7).set_stroke(color, 2),
        Ellipse(width=R * 1.7, height=2 * R).set_stroke(color, 1.5, opacity=0.6),
    )
    return VGroup(disc, shine, curves)


class Solid3D(VGroup):
    """Flat-shaded rotating polyhedron drawn with a painter's sort (pseudo-3D in the 2D engine)."""

    def __init__(self, verts, faces, color=GREEN, size=1.0, dark="#10251A", stroke=None, sw=1.5,
                 ax=0.5, ay=0.6, persp=0.0):
        super().__init__()
        self.V = np.array(verts, dtype=float) * size
        self.F = faces
        self.color_hi, self.color_lo = ManimColor(color), ManimColor(dark)
        self.ax, self.ay, self.persp = ax, ay, persp
        self.origin = np.zeros(3)
        self.stroke_c = stroke or color
        self.sw = sw
        self.polys = [Polygon(*[ORIGIN, RIGHT, UP][:3], stroke_width=sw) for _ in faces]
        self.add(*self.polys)
        self.light = np.array([-0.45, 0.65, 0.6]); self.light /= np.linalg.norm(self.light)
        self.redraw()

    def redraw(self):
        cx, sx, cy, sy = np.cos(self.ax), np.sin(self.ax), np.cos(self.ay), np.sin(self.ay)
        Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
        Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
        W = self.V @ Ry.T @ Rx.T
        order = []
        for k, f in enumerate(self.F):
            pts = W[list(f)]
            n = np.cross(pts[1] - pts[0], pts[2] - pts[0])
            ln = np.linalg.norm(n)
            n = n / ln if ln > 0 else n
            if np.dot(n, pts.mean(axis=0)) < 0:
                n = -n
            vis = n[2] > 0
            lam = max(0.0, float(np.dot(n, self.light)))
            p2 = []
            for q in pts:
                sc = 1.0 / (1.0 - self.persp * q[2]) if self.persp else 1.0
                p2.append(self.origin + np.array([q[0] * sc, q[1] * sc, 0]))
            poly_m = self.polys[k]
            poly_m.set_points_as_corners(p2 + [p2[0]])
            poly_m.set_fill(interpolate_color(self.color_lo, self.color_hi, 0.15 + 0.85 * lam),
                            opacity=1.0 if vis else 0.0)
            poly_m.set_stroke(self.stroke_c, self.sw, opacity=0.9 if vis else 0.0)
            order.append((pts[:, 2].mean(), k))
        order.sort()
        self.submobjects = [self.polys[k] for _, k in order]
        return self

    def place(self, p):
        self.origin = np.array(p, dtype=float)
        return self.redraw()

    def spin(self, wy=0.8, wx=0.0):
        def upd(m, dt):
            m.ay += wy * dt
            m.ax += wx * dt
            m.redraw()
        self.add_updater(upd)
        return self


def cube_solid(**kw):
    v = [(-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)]
    f = [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (0, 3, 7, 4)]
    return Solid3D(v, f, **kw)


def ico_solid(**kw):
    t = (1 + 5 ** 0.5) / 2
    v = [(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t),
         (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]
    v = [tuple(np.array(p) / np.linalg.norm(p)) for p in v]
    f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2),
         (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5),
         (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    return Solid3D(v, f, **kw)


def pyramid_solid(**kw):
    v = [(-1, -0.8, -1), (1, -0.8, -1), (1, -0.8, 1), (-1, -0.8, 1), (0, 1.0, 0)]
    f = [(0, 1, 2, 3), (0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)]
    return Solid3D(v, f, **kw)


# ───────────────────────── workers / matrices / trees ─────────────────────────
def worker(color=GREEN, s=1.0, hat=None):
    head = Circle(radius=0.09, fill_color="#E6B98F", fill_opacity=1, stroke_width=0).move_to([0, 0.24, 0])
    body = RoundedRectangle(width=0.24, height=0.26, corner_radius=0.09, fill_color=color,
                            fill_opacity=1, stroke_width=0).move_to([0, 0.02, 0])
    g = VGroup(body, head)
    if hat:
        g.add(Arc(radius=0.095, start_angle=0, angle=PI).set_fill(hat, 1).set_stroke(width=0
              ).move_to([0, 0.3, 0]))
    return g.scale(s)


def worker_grid(rows, cols, s=0.6, gap=0.26, color=GREEN):
    g = VGroup()
    for r in range(rows):
        for c in range(cols):
            w = worker(color, s)
            w.move_to([(c - (cols - 1) / 2) * gap, ((rows - 1) / 2 - r) * gap * 1.25, 0])
            g.add(w)
    return g


def task_box(s=0.22, color=AMBER):
    return RoundedRectangle(width=s, height=s, corner_radius=s * 0.2, fill_color=color, fill_opacity=1,
                            stroke_width=0)


def matrix(rows, cols, cell=0.42, seed=0, color=GREEN, size=13, numbers=True, vals=None):
    rng = np.random.default_rng(seed)
    g = VGroup()
    cells, nums = VGroup(), VGroup()
    for r in range(rows):
        for c in range(cols):
            sq = RoundedRectangle(width=cell * 0.92, height=cell * 0.92, corner_radius=0.04,
                                  fill_color=PANEL, fill_opacity=1, stroke_color=color,
                                  stroke_width=1, stroke_opacity=0.5)
            sq.move_to([(c - (cols - 1) / 2) * cell, ((rows - 1) / 2 - r) * cell, 0])
            cells.add(sq)
            if numbers:
                v = vals[r][c] if vals is not None else int(rng.integers(0, 10))
                nums.add(T(str(v), size, GREY_L, MEDIUM).move_to(sq))
    br_l = wire([(-cols * cell / 2 - 0.02, rows * cell / 2 + 0.06, 0),
                 (-cols * cell / 2 - 0.14, rows * cell / 2 + 0.06, 0),
                 (-cols * cell / 2 - 0.14, -rows * cell / 2 - 0.06, 0),
                 (-cols * cell / 2 - 0.02, -rows * cell / 2 - 0.06, 0)], GREY_L, 2.5)
    br_r = br_l.copy().flip(UP).move_to([cols * cell / 2 + 0.08, 0, 0])
    g.add(cells, nums, br_l, br_r)
    g.cells, g.nums = cells, nums
    return g


def tree(depth=5, length=1.0, spread=0.5, seed=1, color="#7A5A3C", leaf=GREEN):
    """Recursive tree; returns (branches by generation, leaves)."""
    rng = np.random.default_rng(seed)
    gens = [VGroup() for _ in range(depth)]
    leaves = VGroup()

    def grow(p, ang, ln, d):
        q = p + ln * np.array([np.cos(ang), np.sin(ang), 0])
        gens[d].add(Line(p, q).set_stroke(color, max(1.5, 9 * (0.62 ** d))))
        if d == depth - 1:
            leaves.add(Dot(q, radius=rng.uniform(0.06, 0.11),
                           color=[leaf, GREEN_L, "#4C8A12"][int(rng.integers(0, 3))]).set_opacity(0.9))
            return
        nb = 2 if d < 2 else int(rng.integers(2, 4))
        for i in range(nb):
            a = ang + spread * ((i - (nb - 1) / 2) * 1.1 + rng.uniform(-0.25, 0.25))
            grow(q, a, ln * rng.uniform(0.66, 0.8), d + 1)

    grow(np.array([0.0, 0.0, 0.0]), PI / 2, length, 0)
    return gens, leaves


def arrow(a, b, color=GREY_L, width=3, tip=0.18, buff=0.0):
    ar = Arrow(a, b, buff=buff, stroke_width=width, color=color, tip_length=tip,
               max_tip_length_to_length_ratio=0.5, max_stroke_width_to_length_ratio=50)
    return ar


def callout(text, target, direction=UP, color=GREEN, size=17, dist=0.7):
    """Label with a leader line pointing at target (Mobject or point)."""
    p = target.get_critical_point(direction) if isinstance(target, Mobject) else np.array(target)
    t = T(text, size, WHITE_, MEDIUM)
    t.move_to(p + direction * (dist + t.height / 2 + 0.05)) if abs(direction[1]) > 0.5 else \
        t.next_to(p + direction * dist, direction, buff=0.08)
    ln = Line(p + direction * 0.06, p + direction * dist).set_stroke(color, 2)
    d = Dot(p + direction * 0.06, radius=0.045, color=color)
    return VGroup(d, ln, t)
