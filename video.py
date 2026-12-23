"""KNN vs Logistic Regression - vertical 1080x1920 explainer.
Render:  manim -r 1080,1920 --fps 30 video.py KNNvsLogistic -o knn_vs_logistic_regression
Every scene runs inside self.voiceover(...) blocks; animation run_times are FRACTIONS of the
measured audio duration, so the narration is the timing reference (no fixed waits)."""
import textwrap
import numpy as np
from manim import *
from manim_voiceover import VoiceoverScene
from edge_service import EdgeTTSService, VOICE
from models import fit_all, usd, QUERY_REG, QUERY_CLF
from narration import build_narration

BG, PANEL = "#0A0F1E", "#111A33"
CYAN, BLUE, GREEN, YELLOW, PINK = "#00E5FF", "#2979FF", "#00E676", "#FFD54F", "#FF79C6"

config.pixel_width, config.pixel_height, config.frame_rate = 1080, 1920, 30
config.frame_width, config.frame_height = 9.0, 16.0
config.background_color = BG


def pick_font(candidates, default):
    try:
        import manimpango
        avail = set(manimpango.list_fonts())
    except Exception:
        return default
    for f in candidates:
        if f in avail:
            return f
    print("WARNING: none of %s installed, using %s" % (candidates, default))
    return default


FONT = pick_font(["Inter", "Montserrat", "Poppins", "Roboto", "DejaVu Sans", "Arial"], "Sans")
MONO = pick_font(["JetBrains Mono", "DejaVu Sans Mono", "Consolas", "Courier New"], "Monospace")


def T(text, size=32, color=WHITE, bold=True, maxw=8.2, font=None):
    m = Text(text, font=font or FONT, font_size=size, color=color,
             weight=BOLD if bold else NORMAL)
    if m.width > maxw:
        m.scale_to_fit_width(maxw)
    return m


def f(tr, frac):
    """Animation run_time as a fraction of the narration segment."""
    return max(tr.duration * frac, 0.2)


def usd1(v):
    return f"${v:,.1f}K"


def house_icon(color=CYAN):
    body = Square(1.4, color=color, fill_color=PANEL, fill_opacity=1)
    roof = Triangle(color=color, fill_color=color, fill_opacity=0.9)
    roof.stretch_to_fit_width(1.9).stretch_to_fit_height(0.85).next_to(body, UP, buff=0)
    door = Rectangle(width=0.35, height=0.6, color=YELLOW, fill_color=YELLOW, fill_opacity=1)
    door.move_to(body.get_bottom() + UP * 0.3)
    return VGroup(body, roof, door)


class Plot:
    """Axes with Text tick labels (no LaTeX needed for axes)."""

    def __init__(self, xr, yr, xstep, ystep, w, h, xlabel="", ylabel="", fs=20, labels=True):
        self.ax = Axes(x_range=[xr[0], xr[1], xstep], y_range=[yr[0], yr[1], ystep],
                       x_length=w, y_length=h, tips=False,
                       axis_config={"color": GREY_B, "stroke_width": 2, "include_numbers": False})
        parts = VGroup(self.ax)
        ya = 0 if xr[0] < 0 < xr[1] else xr[0]
        for v in np.arange(xr[0], xr[1] + 1e-9, xstep):
            parts.add(T(f"{v:g}", fs, GREY_B, bold=False).next_to(self.ax.c2p(v, yr[0]), DOWN, buff=0.1))
        for v in np.arange(yr[0], yr[1] + 1e-9, ystep):
            parts.add(T(f"{v:g}", fs, GREY_B, bold=False).next_to(self.ax.c2p(ya, v), LEFT, buff=0.1))
        if labels:
            parts.add(T(xlabel, fs + 6, CYAN).next_to(self.ax, DOWN, buff=0.6))
            parts.add(T(ylabel, fs + 6, CYAN, maxw=6.0).rotate(PI / 2).next_to(self.ax, LEFT, buff=0.7))
        self.group = parts

    def p(self, x, y):
        return self.ax.c2p(x, y)


def dots(plot, xs, ys, color, r=0.05, op=0.8):
    return VGroup(*[Dot(plot.p(x, y), radius=r, color=color, fill_opacity=op) for x, y in zip(xs, ys)])


def ring(point, color=GREEN, r=0.17, w=4):
    return Circle(radius=r, color=color, stroke_width=w).move_to(point)


def tag(text, anchor_pt, direction, color=YELLOW):
    t = T(text, 24, color, maxw=3.5)
    box = SurroundingRectangle(t, buff=0.12, color=color, fill_color=PANEL, fill_opacity=0.95, stroke_width=2)
    g = VGroup(box, t).next_to(anchor_pt, direction, buff=0.5)
    if g.get_left()[0] < -4.4:
        g.shift(RIGHT * (-4.4 - g.get_left()[0]))
    if g.get_right()[0] > 4.4:
        g.shift(LEFT * (g.get_right()[0] - 4.4))
    line = Line(anchor_pt, g.get_edge_center(-direction), color=color, stroke_width=2)
    return VGroup(line, g)


def pick_pair(df):
    a, p, b = df.area_m2.values, df.house_price_thousands_usd.values, df.bedrooms.values
    best, score = (0, 1), -1
    for i in range(len(df)):
        if not 90 < a[i] < 200:
            continue
        m = np.where((np.abs(a - a[i]) <= 2) & (b == b[i]) & (np.arange(len(df)) > i))[0]
        for j in m:
            if abs(p[j] - p[i]) > score:
                best, score = (i, j), abs(p[j] - p[i])
    return best


def boundary(pl, c0, cp, cd, offset=0.0, color=YELLOW, dashed=False, ymax=700):
    ds = np.linspace(0, 40, 200)
    ps = (offset - c0 - cd * ds) / cp
    pts = [pl.p(d, p) for d, p in zip(ds, ps) if 0 <= p <= ymax]
    if len(pts) < 2:
        pts = [pl.p(0, 0), pl.p(0.05, 0)]
    m = VMobject(color=color, stroke_width=5).set_points_as_corners(pts)
    return DashedVMobject(m, num_dashes=40) if dashed else m


CODE_KW = {"from": PINK, "import": PINK, "make_pipeline": CYAN, "StandardScaler": CYAN,
           "KNeighborsRegressor": CYAN, "LogisticRegression": CYAN, "n_neighbors": YELLOW,
           "max_iter": YELLOW, "predict": GREEN, "predict_proba": GREEN, "fit": GREEN}

KNN_CODE = ["from sklearn.pipeline import make_pipeline",
            "from sklearn.preprocessing import StandardScaler",
            "from sklearn.neighbors import KNeighborsRegressor",
            " ",
            "knn = make_pipeline(",
            "    StandardScaler(),",
            "    KNeighborsRegressor(n_neighbors=5)",
            ")",
            "knn.fit(X_train, y_train)",
            "prediction = knn.predict(X_test)"]
LOG_CODE = ["from sklearn.pipeline import make_pipeline",
            "from sklearn.preprocessing import StandardScaler",
            "from sklearn.linear_model import LogisticRegression",
            " ",
            "logistic = make_pipeline(",
            "    StandardScaler(),",
            "    LogisticRegression(max_iter=1000)",
            ")",
            "logistic.fit(X_train, y_train)",
            "probability = logistic.predict_proba(X_test)[:, 1]"]


def code_block(lines, width=5.0):
    items = []
    for l in lines:
        if l.strip() == "":
            # blank line: an invisible box instead of Text (empty Text crashes manim)
            items.append(Rectangle(width=0.01, height=0.3, stroke_opacity=0, fill_opacity=0))
        else:
            items.append(
                Text(
                    l,
                    font=MONO,
                    font_size=22,
                    color=WHITE,
                    disable_ligatures=True
                )
            )
    rows = VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
    rows.scale_to_fit_width(width)
    bg = RoundedRectangle(corner_radius=0.2, width=rows.width + 0.4, height=rows.height + 0.4,
                          color=BLUE, fill_color=PANEL, fill_opacity=1, stroke_width=2).move_to(rows)
    return rows, VGroup(bg, rows)

def hl_rect(rows, a, b, panel_w):
    top, bot = rows[a].get_top()[1] + 0.08, rows[b].get_bottom()[1] - 0.08
    r = Rectangle(width=panel_w - 0.1, height=top - bot, color=YELLOW, stroke_width=2,
                  fill_color=YELLOW, fill_opacity=0.15)
    return r.move_to([rows.get_center()[0], (top + bot) / 2, 0])


class KNNvsLogistic(VoiceoverScene):
    # ------------------------------------------------------------------ helpers
    def hdr(self, text, color=CYAN):
        new = T(text, 44, color).move_to(UP * 7.0)
        a = FadeIn(new, shift=DOWN * 0.2) if self._hdr is None else ReplacementTransform(self._hdr, new)
        self._hdr = new
        return a

    def cap(self, text, y=-7.0, size=32, color=WHITE, wrap=30):
        new = T(textwrap.fill(text, wrap), size, color, bold=False).move_to(UP * y)
        a = FadeIn(new) if self._cap is None else ReplacementTransform(self._cap, new)
        self._cap = new
        return a

    def wipe(self):
        keep = [self._hdr, self._cap]
        return [FadeOut(m) for m in self.mobjects if all(m is not k for k in keep)]

    def reg_plot(self, w=7.0, h=8.0, center=(0.35, -0.8, 0), r=0.045, op=0.75, fs=20, labels=True, tiny=False):
        R = self.R
        pl = Plot((0, 300), (0, 700), 50 if not tiny else 100, 100 if not tiny else 200, w, h,
                  "Area (m2)", "Price ($ thousands)", fs=fs, labels=labels)
        pl.group.move_to(np.array(center, dtype=float))
        d = dots(pl, R["Xr_tr"].area_m2.values, R["yr_tr"].values, CYAN, r=r, op=op)
        return pl, d

    def clf_plot(self, w=7.0, h=7.0, center=(0.35, -1.0, 0), r=0.045, fs=20, labels=True, tiny=False):
        R = self.R
        pl = Plot((0, 40), (0, 700), 10, 100 if not tiny else 200, w, h,
                  "Distance to city (km)", "Price ($ thousands)", fs=fs, labels=labels)
        pl.group.move_to(np.array(center, dtype=float))
        X, y = R["Xc_tr"], R["yc_tr"].values
        sold, not_sold = X[y == 1], X[y == 0]
        g = dots(pl, sold.distance_to_city_km.values, sold.house_price_thousands_usd.values, GREEN, r=r)
        p = dots(pl, not_sold.distance_to_city_km.values, not_sold.house_price_thousands_usd.values, PINK, r=r)
        return pl, g, p

    def gd_coefs(self, w, b):
        mu, sd = self.R["gd_scaler"]
        return (b - w[0] * mu[0] / sd[0] - w[1] * mu[1] / sd[1], w[0] / sd[0], w[1] / sd[1])

    # ------------------------------------------------------------------ main
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(EdgeTTSService(voice=VOICE, rate="+5%"))
        self.R = fit_all()
        self.N = build_narration(self.R)
        self._hdr, self._cap = None, None
        for scene in (self.scene_hook, self.scene_data, self.scene_knn_intro, self.scene_knn_regression,
                      self.scene_knn_learns, self.scene_logistic_intro, self.scene_logistic_learns,
                      self.scene_code, self.scene_compare, self.scene_recap):
            scene()

    # ------------------------------------------------------------------ Scene 1
    def scene_hook(self):
        N = self.N
        q = T("How can a computer\nlearn from hundreds\nof houses and predict\none it has never seen?", 46).move_to(UP * 2)
        with self.voiceover(N["S1a"]) as tr:
            self.play(Write(q), run_time=f(tr, 0.6))
            self.play(q.animate.set_color(CYAN), run_time=f(tr, 0.2))
        house = house_icon().scale(1.3).move_to(UP * 3.2)
        qd = QUERY_REG
        info = VGroup(T(f"Area: {qd['area_m2']:.0f} m2", 38), T(f"Bedrooms: {qd['bedrooms']}", 38),
                      T(f"Distance to city: {qd['distance_to_city_km']:g} km", 38),
                      T("Price: ?", 54, YELLOW)).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        info.next_to(house, DOWN, buff=0.9)
        with self.voiceover(N["S1b"]) as tr:
            self.play(FadeOut(q), FadeIn(house, scale=0.5), run_time=f(tr, 0.2))
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in info], lag_ratio=0.5), run_time=f(tr, 0.55))
            self.play(Indicate(info[-1], color=YELLOW, scale_factor=1.2), run_time=f(tr, 0.15))

    # ------------------------------------------------------------------ Scene 2
    def scene_data(self):
        N, R = self.N, self.R
        df = R["df"]
        pl = Plot((0, 300), (0, 700), 50, 100, 7.0, 8.0, "Area (m2)", "Price ($ thousands)")
        pl.group.move_to([0.35, -0.8, 0])
        badge = T("Synthetic educational data: 500 houses", 28, YELLOW).move_to(UP * 5.4)
        with self.voiceover(N["S2a"]) as tr:
            self.play(*self.wipe(), self.hdr("Meet the data"), self.cap("Supervised learning: examples with known answers"),
                      run_time=f(tr, 0.2))
            self.play(FadeIn(pl.group), FadeIn(badge), run_time=f(tr, 0.5))
        all_dots = dots(pl, df.area_m2.values, df.house_price_thousands_usd.values, CYAN, r=0.045, op=0.75)
        i, j = pick_pair(df)
        ra, rb = df.iloc[i], df.iloc[j]
        hi, lo = (ra, rb) if ra.house_price_thousands_usd >= rb.house_price_thousands_usd else (rb, ra)
        ph = pl.p(hi.area_m2, hi.house_price_thousands_usd)
        pw = pl.p(lo.area_m2, lo.house_price_thousands_usd)
        marks = VGroup(ring(ph, YELLOW), ring(pw, YELLOW))
        tags = VGroup(tag(f"{hi.area_m2:.0f} m2, {hi.bedrooms} bd, {usd(hi.house_price_thousands_usd)}", ph, UP),
                      tag(f"{lo.area_m2:.0f} m2, {lo.bedrooms} bd, {usd(lo.house_price_thousands_usd)}", pw, DOWN))
        with self.voiceover(N["S2b"]) as tr:
            self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in all_dots], lag_ratio=0.004),
                      self.cap("Same area, different price: noise and hidden factors"), run_time=f(tr, 0.45))
            self.play(Create(marks), run_time=f(tr, 0.15))
            self.play(FadeIn(tags), run_time=f(tr, 0.2))
        cols = ["area_m2", "bedrooms", "distance_to_city_km", "house_price_thousands_usd"]
        names = ["Area", "Beds", "Dist", "Price"]
        C = df[cols].corr().values
        cell = 1.75
        cells, vals = VGroup(), VGroup()
        for r in range(4):
            for c in range(4):
                v = C[r, c]
                col = interpolate_color(ManimColor(PANEL), ManimColor(CYAN if v >= 0 else PINK), abs(v))
                sq = Square(cell, color=BG, stroke_width=2, fill_color=col, fill_opacity=1)
                sq.move_to([0.5 + (c - 1.5) * cell, 1.0 + (1.5 - r) * cell, 0])
                cells.add(sq)
                vals.add(T(f"{v:.2f}", 30, WHITE).move_to(sq))
        labs = VGroup(*[T(names[r], 26, CYAN).move_to([0.5 - 2 * cell - 0.55, 1.0 + (1.5 - r) * cell, 0]) for r in range(4)],
                      *[T(names[c], 26, CYAN).move_to([0.5 + (c - 1.5) * cell, 1.0 + 2 * cell + 0.3, 0]) for c in range(4)])
        with self.voiceover(N["S2c"]) as tr:
            self.play(*self.wipe(), self.cap("Correlation is not causation", color=YELLOW), run_time=f(tr, 0.15))
            self.play(LaggedStart(*[FadeIn(s) for s in cells], lag_ratio=0.06), FadeIn(labs), run_time=f(tr, 0.45))
            self.play(LaggedStart(*[FadeIn(v) for v in vals], lag_ratio=0.04), run_time=f(tr, 0.3))

    # ------------------------------------------------------------------ Scene 3
    def scene_knn_intro(self):
        N, R = self.N, self.R
        pl, d = self.reg_plot()
        qa = QUERY_REG["area_m2"]
        guide = DashedLine(pl.p(qa, 0), pl.p(qa, 700), color=YELLOW, stroke_width=3)
        mark = Triangle(color=YELLOW, fill_color=YELLOW, fill_opacity=1).scale(0.16).move_to(pl.p(qa, 0))
        qlab = T("query house", 24, YELLOW).next_to(guide, UP, buff=0.1)
        xs, ys = R["Xr_tr"].area_m2.values, R["yr_tr"].values
        idx = R["nbr_idx"]
        rings5 = VGroup(*[ring(pl.p(xs[k], ys[k]), GREEN) for k in idx[:5]])
        rings25 = VGroup(*[ring(pl.p(xs[k], ys[k]), BLUE, r=0.13, w=3) for k in idx[:25]])
        with self.voiceover(N["S3a"]) as tr:
            self.play(*self.wipe(), self.hdr("K-Nearest Neighbors"), self.cap("Look at the most similar houses"),
                      FadeIn(pl.group), run_time=f(tr, 0.15))
            self.play(LaggedStart(*[FadeIn(x) for x in d], lag_ratio=0.004), run_time=f(tr, 0.3))
            self.play(Create(guide), FadeIn(mark), FadeIn(qlab), run_time=f(tr, 0.15))
            self.play(LaggedStart(*[Create(r) for r in rings5], lag_ratio=0.6), run_time=f(tr, 0.3))
        pk = R["pred_by_k"]
        with self.voiceover(N["S3b"]) as tr:
            self.play(FadeOut(rings5[1:]), self.cap(f"K = 1  ->  {usd(pk[1])}  (jumpy)", color=GREEN), run_time=f(tr, 0.25))
            self.play(FadeIn(rings5[1:]), self.cap(f"K = 5  ->  {usd(pk[5])}", color=GREEN), run_time=f(tr, 0.3))
            self.play(FadeIn(rings25[5:]), self.cap(f"K = 25  ->  {usd(pk[25])}  (smooth)", color=BLUE), run_time=f(tr, 0.3))

    # ------------------------------------------------------------------ Scene 4
    def scene_knn_regression(self):
        N, R = self.N, self.R
        X, y = R["Xr_tr"], R["yr_tr"].values
        idx, dd = R["nbr_idx"][:5], R["nbr_dist"][:5]
        xs = [-3.9, -2.6, -1.25, 0.25, 1.9, 3.5]
        fs = 26

        def row(vals, yy, color=WHITE):
            return VGroup(*[T(v, fs, color, maxw=1.3).move_to([x, yy, 0]) for v, x in zip(vals, xs)])
        head = row(["#", "Area", "Beds", "Km", "Dist", "Price"], 5.3, CYAN)
        rule = Line([-4.3, 4.9, 0], [4.3, 4.9, 0], color=BLUE)
        qd = QUERY_REG
        qrow = row(["Q", f"{qd['area_m2']:.0f}", f"{qd['bedrooms']}", f"{qd['distance_to_city_km']:g}", "0", "?"], 4.35, YELLOW)
        rows = [row([str(i + 1), f"{X.area_m2.iloc[k]:.0f}", f"{X.bedrooms.iloc[k]}",
                     f"{X.distance_to_city_km.iloc[k]:.1f}", f"{dd[i]:.2f}", ""], 3.45 - i * 0.85, WHITE)
                for i, k in enumerate(idx)]
        prices = [T(usd1(y[k]), fs, GREEN, maxw=1.4).move_to([xs[5], 3.45 - i * 0.85, 0]) for i, k in enumerate(idx)]
        with self.voiceover(N["S4a"]) as tr:
            self.play(*self.wipe(), self.hdr("KNN regression"),
                      self.cap("Distance is measured on standardized features"), run_time=f(tr, 0.15))
            self.play(FadeIn(VGroup(head[:5], rule, qrow[:5])), run_time=f(tr, 0.2))
            self.play(LaggedStart(*[FadeIn(r[:5], shift=RIGHT * 0.2) for r in rows], lag_ratio=0.4), run_time=f(tr, 0.5))
        with self.voiceover(N["S4b"]) as tr:
            self.play(FadeIn(head[5]), FadeIn(qrow[5]), self.cap("The 5 nearest neighbors (K = 5)"), run_time=f(tr, 0.2))
            self.play(LaggedStart(*[FadeIn(p, scale=1.3) for p in prices], lag_ratio=0.3), run_time=f(tr, 0.6))
        formula = MathTex(r"\hat{y}=\frac{1}{K}\sum_{i=1}^{K}y_i", color=WHITE).scale(1.2).move_to(UP * -0.4)
        sumtxt = T("(" + " + ".join(f"{y[k]:.1f}" for k in idx) + ") / 5", 30, CYAN).move_to(UP * -2.2)
        res = T(f"Prediction = {usd1(R['pred_knn'])}", 52, PINK)
        box = SurroundingRectangle(res, buff=0.3, color=PINK, fill_color=PANEL, fill_opacity=1)
        resg = VGroup(box, res).move_to(UP * -4.3)
        with self.voiceover(N["S4c"]) as tr:
            self.play(Write(formula), self.cap("Uniform-weighted average of neighbors"), run_time=f(tr, 0.3))
            self.play(FadeIn(sumtxt, shift=UP * 0.2), run_time=f(tr, 0.25))
            self.play(FadeIn(resg, scale=0.8), run_time=f(tr, 0.3))
        pl, d = self.reg_plot(r=0.04, op=0.4)
        sx, sy = R["sweep_x"], R["sweep_y"]
        curve = VMobject(color=PINK, stroke_width=6).set_points_as_corners([pl.p(a, b) for a, b in zip(sx, sy)])
        t = ValueTracker(float(sx[0]))
        pdot = Dot(radius=0.14, color=PINK)
        pdot.add_updater(lambda m: m.move_to(pl.p(t.get_value(), float(np.interp(t.get_value(), sx, sy)))))
        label = always_redraw(lambda: T(
            f"area {t.get_value():.0f} m2  ->  {usd(float(np.interp(t.get_value(), sx, sy)))}", 34, PINK).move_to(UP * 5.2))
        with self.voiceover(N["S4d"]) as tr:
            self.play(*self.wipe(), FadeIn(pl.group), FadeIn(d),
                      self.cap(f"{QUERY_REG['bedrooms']} bedrooms, {QUERY_REG['distance_to_city_km']:g} km from city held fixed"),
                      run_time=f(tr, 0.2))
            self.add(pdot, label)
            self.play(Create(curve, run_time=f(tr, 0.7), rate_func=linear),
                      t.animate(run_time=f(tr, 0.7), rate_func=linear).set_value(float(sx[-1])))
        pdot.clear_updaters()
        self.remove(label)

    # ------------------------------------------------------------------ Scene 5
    def scene_knn_learns(self):
        N, R = self.N, self.R
        rng = np.random.default_rng(1)
        panel = RoundedRectangle(corner_radius=0.3, width=8.0, height=4.2, color=BLUE,
                                 fill_color=PANEL, fill_opacity=1).move_to(UP * 3.0)
        title = T("Stored training set: 400 houses", 28, BLUE).move_to(panel.get_top() + DOWN * 0.45)
        dts = VGroup(*[Dot(radius=0.06, color=CYAN).move_to([rng.uniform(-4, 4), rng.uniform(-6.5, -3), 0])
                       for _ in range(120)])
        tgt = [[rng.uniform(-3.6, 3.6), rng.uniform(1.4, 4.2), 0] for _ in range(120)]
        star = Star(outer_radius=0.3, inner_radius=0.13, color=YELLOW, fill_opacity=1).move_to([3.8, -5.0, 0])
        with self.voiceover(N["S5a"]) as tr:
            self.play(*self.wipe(), self.hdr("How KNN learns"),
                      self.cap("fit = store the examples", color=CYAN), FadeIn(panel), FadeIn(title), FadeIn(dts),
                      run_time=f(tr, 0.15))
            self.play(LaggedStart(*[d.animate.move_to(p) for d, p in zip(dts, tgt)], lag_ratio=0.01), run_time=f(tr, 0.4))
            self.play(FadeIn(star), star.animate.move_to([0, -2.0, 0]), self.cap("predict = search for nearest neighbors", color=YELLOW),
                      run_time=f(tr, 0.2))
            sweep = Circle(radius=0.2, color=YELLOW).move_to(star)
            self.play(sweep.animate.scale(14).set_opacity(0), run_time=f(tr, 0.2))
        mu, sd = R["scaler_mean"], R["scaler_std"]
        X = R["Xr_tr"]
        ar, dr = np.ptp(X.area_m2.values), np.ptp(X.distance_to_city_km.values)
        b1 = Rectangle(width=7.0, height=0.6, color=CYAN, fill_color=CYAN, fill_opacity=0.9).move_to([0, -0.6, 0])
        b2 = Rectangle(width=7.0 * dr / ar, height=0.6, color=PINK, fill_color=PINK, fill_opacity=0.9).move_to([0, -2.8, 0])
        b2.align_to(b1, LEFT)
        l1 = T(f"Area: spans {ar:.0f} m2", 28, CYAN).next_to(b1, UP, buff=0.2).align_to(b1, LEFT)
        l2 = T(f"Distance: spans {dr:.0f} km", 28, PINK).next_to(b2, UP, buff=0.2).align_to(b1, LEFT)
        n1 = Rectangle(width=3.5, height=0.6, color=CYAN, fill_color=CYAN, fill_opacity=0.9).move_to(b1)
        n2 = Rectangle(width=3.5, height=0.6, color=PINK, fill_color=PINK, fill_opacity=0.9).move_to(b2)
        n1.move_to([0, -0.6, 0]); n2.move_to([0, -2.8, 0])
        zform = T("z = (x - mean) / std", 44, YELLOW).move_to(UP * -4.8)
        with self.voiceover(N["S5b"]) as tr:
            self.play(*self.wipe(), FadeIn(VGroup(b1, b2, l1, l2)), self.cap("Raw units: distance would be dominated by area"),
                      run_time=f(tr, 0.25))
            self.play(Write(zform), run_time=f(tr, 0.2))
            self.play(ReplacementTransform(b1, n1), ReplacementTransform(b2, n2),
                      self.cap("Same scale. Mean and std come from training data only.", color=GREEN), run_time=f(tr, 0.35))

    # ------------------------------------------------------------------ Scene 6
    def scene_logistic_intro(self):
        N = self.N
        question = T("Will it sell\nwithin 30 days?", 60, WHITE).move_to(UP * 3.5)
        no = VGroup(RoundedRectangle(corner_radius=0.2, width=3.4, height=1.3, color=PINK, fill_color=PANEL, fill_opacity=1),
                    T("0 = No", 40, PINK)).move_to([-2.2, 0.0, 0])
        yes = VGroup(RoundedRectangle(corner_radius=0.2, width=3.4, height=1.3, color=GREEN, fill_color=PANEL, fill_opacity=1),
                     T("1 = Yes", 40, GREEN)).move_to([2.2, 0.0, 0])
        for g in (no, yes):
            g[1].move_to(g[0])
        with self.voiceover(N["S6a"]) as tr:
            self.play(*self.wipe(), self.hdr("Logistic Regression", GREEN),
                      self.cap("A classification algorithm", color=YELLOW), run_time=f(tr, 0.15))
            self.play(Write(question), run_time=f(tr, 0.35))
            self.play(FadeIn(no, shift=UP * 0.3), FadeIn(yes, shift=UP * 0.3), run_time=f(tr, 0.3))
        zeq = MathTex(r"z=", r"\beta_0", r"+\beta_1x_1", r"+\cdots+", r"\beta_px_p", color=CYAN).scale(1.1).move_to(UP * 5.3)
        peq = MathTex(r"P(Y=1\mid X)=\frac{1}{1+e^{-z}}", color=YELLOW).scale(1.1).move_to(UP * 3.6)
        for e in (zeq, peq):
            if e.width > 8.2:
                e.scale_to_fit_width(8.2)
        pl = Plot((-6, 6), (0, 1), 2, 0.5, 7.0, 4.6, "score z", "P(sold)", fs=20)
        pl.group.move_to([0.4, -2.0, 0])
        sig = lambda z: 1 / (1 + np.exp(-z))
        curve = pl.ax.plot(sig, x_range=[-6, 6], color=GREEN, stroke_width=6)
        half = DashedLine(pl.p(-6, 0.5), pl.p(6, 0.5), color=GREY_B, stroke_width=2)
        t = ValueTracker(-5.0)
        dot = Dot(radius=0.14, color=YELLOW)
        dot.add_updater(lambda m: m.move_to(pl.p(t.get_value(), sig(t.get_value()))))
        read = always_redraw(lambda: T(f"z = {t.get_value():+.1f}    P = {sig(t.get_value()):.2f}", 34, YELLOW).move_to(UP * 2.1))
        with self.voiceover(N["S6b"]) as tr:
            self.play(*self.wipe(), self.cap("Output always stays between 0 and 1"), run_time=f(tr, 0.1))
            self.play(LaggedStart(*[Write(m) for m in zeq], lag_ratio=0.5), run_time=f(tr, 0.25))
            self.play(Write(peq), run_time=f(tr, 0.2))
            self.play(FadeIn(pl.group), FadeIn(half), Create(curve), run_time=f(tr, 0.25))
            self.add(dot, read)
            self.play(t.animate(run_time=f(tr, 0.2), rate_func=linear).set_value(5.0))
        dot.clear_updaters()
        self.remove(read)

    # ------------------------------------------------------------------ Scene 7
    def scene_logistic_learns(self):
        N, R = self.N, self.R
        pl, g, p = self.clf_plot()
        legend = VGroup(VGroup(Dot(color=GREEN), T("sold in 30 days", 26, GREEN)).arrange(RIGHT, buff=0.2),
                        VGroup(Dot(color=PINK), T("not sold", 26, PINK)).arrange(RIGHT, buff=0.2)).arrange(RIGHT, buff=0.8)
        legend.move_to(UP * 4.9)
        snaps = R["gd"]
        c = self.gd_coefs(snaps[0][1], snaps[0][2])
        line = boundary(pl, *c)
        with self.voiceover(N["S7a"]) as tr:
            self.play(*self.wipe(), self.hdr("Logistic Regression learns", GREEN),
                      self.cap("Overlap is normal in real data"), FadeIn(pl.group), FadeIn(legend), run_time=f(tr, 0.15))
            self.play(LaggedStart(*[FadeIn(x) for x in list(g) + list(p)], lag_ratio=0.004), run_time=f(tr, 0.4))
            self.play(Create(line), self.cap("Initial guess for the p = 0.5 boundary", color=YELLOW), run_time=f(tr, 0.3))
        loss = MathTex(r"L=-\frac{1}{N}\sum_{i=1}^{N}", r"\left[y_i\log(p_i)+(1-y_i)\log(1-p_i)\right]",
                       color=WHITE).arrange(DOWN, buff=0.15).move_to(UP * 5.5)
        if loss.width > 8.0:
            loss.scale_to_fit_width(8.0)
        rd = T(f"iteration {snaps[0][0]}   loss {snaps[0][3]:.3f}", 30, YELLOW).move_to(UP * 3.6)
        with self.voiceover(N["S7b"]) as tr:
            self.play(FadeOut(legend), Write(loss), FadeIn(rd), run_time=f(tr, 0.25))
            for it, w, b, l in snaps[1:]:
                nl = boundary(pl, *self.gd_coefs(w, b))
                nr = T(f"iteration {it}   loss {l:.3f}", 30, YELLOW).move_to(UP * 3.6)
                self.play(ReplacementTransform(line, nl), ReplacementTransform(rd, nr), run_time=f(tr, 0.1))
                line, rd = nl, nr
            c0, cp, cd = R["coef_orig"]
            final = boundary(pl, c0, cp, cd, color=YELLOW)
            lo = boundary(pl, c0, cp, cd, offset=-1.0986, color=PINK, dashed=True)
            hi = boundary(pl, c0, cp, cd, offset=1.0986, color=GREEN, dashed=True)
            nr = T("fitted model (scikit-learn)", 30, GREEN).move_to(UP * 3.6)
            self.play(ReplacementTransform(line, final), ReplacementTransform(rd, nr), FadeIn(lo), FadeIn(hi),
                      self.cap("Solid: p = 0.5   Dashed: p = 0.25 and 0.75", color=YELLOW), run_time=f(tr, 0.2))
        prob, cls = R["prob_sold"], R["class_sold"]
        star = Star(outer_radius=0.28, inner_radius=0.12, color=YELLOW, fill_opacity=1).move_to(
            pl.p(QUERY_CLF["distance_to_city_km"], QUERY_CLF["house_price_thousands_usd"]))
        starlab = tag(f"new house {usd(QUERY_CLF['house_price_thousands_usd'])}, {QUERY_CLF['distance_to_city_km']:g} km",
                      star.get_center(), UP)
        mbg = RoundedRectangle(corner_radius=0.25, width=7.0, height=0.5, color=GREY_B, fill_color=PANEL, fill_opacity=1).move_to(UP * 4.3)
        mfill = Rectangle(width=7.0 * prob, height=0.5, color=GREEN, fill_color=GREEN, fill_opacity=1)
        mfill.align_to(mbg, LEFT).align_to(mbg, UP)
        mid = Line(mbg.get_top() + UP * 0.1, mbg.get_bottom() + DOWN * 0.1, color=YELLOW, stroke_width=4)
        ptxt = T(f"P(sells in 30 days) = {prob:.2f}", 38, YELLOW).move_to(UP * 5.4)
        ctxt = T(f"threshold 0.5  ->  predict class {cls}", 32, GREEN if cls else PINK).move_to(UP * 3.5)
        with self.voiceover(N["S7c"]) as tr:
            self.play(FadeOut(loss), FadeOut(nr), FadeIn(star), FadeIn(starlab), run_time=f(tr, 0.2))
            self.play(FadeIn(mbg), FadeIn(mid), GrowFromEdge(mfill, LEFT), Write(ptxt), run_time=f(tr, 0.35))
            self.play(FadeIn(ctxt), self.cap("The threshold can change with the application"), run_time=f(tr, 0.2))
        self.R["_clf_final"] = (c0, cp, cd)

    # ------------------------------------------------------------------ Scene 8
    def scene_code(self):
        N, R = self.N, self.R
        rows, panel = code_block(KNN_CODE)
        panel.move_to([-1.85, 2.4, 0])
        pw = panel[0].width
        pl, d = self.reg_plot(w=2.7, h=4.2, center=(2.95, 2.4, 0), r=0.03, fs=14, labels=False, tiny=True)
        sx, sy = R["sweep_x"], R["sweep_y"]
        curve = VMobject(color=PINK, stroke_width=4).set_points_as_corners([pl.p(a, b) for a, b in zip(sx, sy)])
        hl = hl_rect(rows, 4, 7, pw)
        EY = -4.4
        with self.voiceover(N["S8a"]) as tr:
            self.play(*self.wipe(), self.hdr("Code + model, side by side"), FadeIn(panel), FadeIn(pl.group), FadeIn(d),
                      self.cap("Scale first, then KNN regressor", y=EY, size=34, wrap=24), run_time=f(tr, 0.25))
            self.play(FadeIn(hl), run_time=f(tr, 0.2))
            hl2 = hl_rect(rows, 6, 6, pw)
            self.play(ReplacementTransform(hl, hl2), self.cap("n_neighbors=5  means  K = 5", y=EY, size=34, wrap=24, color=YELLOW),
                      run_time=f(tr, 0.3))
        with self.voiceover(N["S8b"]) as tr:
            hl3 = hl_rect(rows, 8, 8, pw)
            self.play(ReplacementTransform(hl2, hl3), Indicate(d, color=YELLOW, scale_factor=1.05),
                      self.cap("fit: store the scaled training houses", y=EY, size=34, wrap=24), run_time=f(tr, 0.4))
            hl4 = hl_rect(rows, 9, 9, pw)
            self.play(ReplacementTransform(hl3, hl4), Create(curve),
                      self.cap("predict: find neighbors, average prices", y=EY, size=34, wrap=24, color=PINK), run_time=f(tr, 0.4))
        rows2, panel2 = code_block(LOG_CODE)
        panel2.move_to(panel)
        pl2, g2, p2 = self.clf_plot(w=2.7, h=4.2, center=(2.95, 2.4, 0), r=0.03, fs=14, labels=False, tiny=True)
        c0, cp, cd = R["_clf_final"]
        bline = boundary(pl2, c0, cp, cd)
        star = Star(outer_radius=0.2, inner_radius=0.09, color=YELLOW, fill_opacity=1).move_to(
            pl2.p(QUERY_CLF["distance_to_city_km"], QUERY_CLF["house_price_thousands_usd"]))
        hl5 = hl_rect(rows2, 4, 7, pw)
        with self.voiceover(N["S8c"]) as tr:
            self.play(FadeOut(panel), FadeOut(hl4), FadeOut(pl.group), FadeOut(d), FadeOut(curve),
                      FadeIn(panel2), FadeIn(pl2.group), FadeIn(g2), FadeIn(p2),
                      self.cap("Same pattern: scale, then fit", y=EY, size=34, wrap=24), run_time=f(tr, 0.3))
            self.play(FadeIn(hl5), Create(bline), run_time=f(tr, 0.3))
            hl6 = hl_rect(rows2, 8, 8, pw)
            self.play(ReplacementTransform(hl5, hl6), self.cap("fit: learn coefficients", y=EY, size=34, wrap=24, color=GREEN),
                      run_time=f(tr, 0.25))
        with self.voiceover(N["S8d"]) as tr:
            hl7 = hl_rect(rows2, 9, 9, pw)
            self.play(ReplacementTransform(hl6, hl7), FadeIn(star),
                      self.cap(f"[:, 1] = P(class 1) = {R['prob_sold']:.2f} for the new house", y=EY, size=34, wrap=24, color=YELLOW),
                      run_time=f(tr, 0.5))

    # ------------------------------------------------------------------ Scene 9
    def scene_compare(self):
        N, R = self.N, self.R
        data = [("Task", "Predict price", "Predict sale in 30 days"),
                ("Output", "Number", "Probability + class"),
                ("Mechanism", "Nearby houses", "Linear score + sigmoid"),
                ("Learning", "Stores examples", "Fits coefficients"),
                ("Key choice", "K", "Regularization, threshold"),
                ("Strength", "Local patterns", "Fast, interpretable"),
                ("Limitation", "Slow predict, needs scaling", "Linear boundary")]
        cx = [-3.3, -0.55, 2.7]
        rh = 1.15
        y0 = 5.0

        def mk(vals, yy, colors):
            out = VGroup()
            for v, x, col in zip(vals, cx, colors):
                m = T(textwrap.fill(v, 15), 24, col, maxw=2.7).move_to([x, yy, 0])
                out.add(m)
            return out
        head = mk(("", "KNN Regression", "Logistic Regression"), y0 + 0.2, (WHITE, CYAN, GREEN))
        rows = [mk(r, y0 - 0.9 - i * rh, (YELLOW, WHITE, WHITE)) for i, r in enumerate(data)]
        bgs = [Rectangle(width=8.6, height=rh - 0.08, color=PANEL, fill_color=PANEL, fill_opacity=1).move_to([0, y0 - 0.9 - i * rh, 0])
               for i in range(len(data))]
        with self.voiceover(N["S9a"]) as tr:
            self.play(*self.wipe(), self.hdr("Compare the two models"), self.cap("Different tasks, different tools"),
                      FadeIn(head), run_time=f(tr, 0.2))
            self.play(FadeIn(bgs[0]), FadeIn(rows[0], shift=UP * 0.2), run_time=f(tr, 0.4))
        for i, key in zip(range(1, 7), ["S9b", "S9c", "S9d", "S9e", "S9f", "S9g"]):
            with self.voiceover(N[key]) as tr:
                self.play(FadeIn(bgs[i]), FadeIn(rows[i], shift=UP * 0.2), run_time=f(tr, 0.4))
        panel = RoundedRectangle(corner_radius=0.25, width=8.4, height=2.2, color=BLUE, fill_color=PANEL, fill_opacity=1).move_to(UP * -5.0)
        m1 = T(f"KNN MAE (test): {usd1(R['mae'])}", 34, CYAN)
        m2 = T(f"Logistic ROC-AUC (test): {R['auc']:.2f}", 34, GREEN)
        mg = VGroup(m1, m2).arrange(DOWN, buff=0.35).move_to(panel)
        with self.voiceover(N["S9h"]) as tr:
            self.play(FadeIn(panel), FadeIn(mg), self.cap("Different metrics: do not compare directly", color=YELLOW, y=-7.0),
                      run_time=f(tr, 0.4))

    # ------------------------------------------------------------------ Scene 10
    def scene_recap(self):
        N, R = self.N, self.R
        plA, dA = self.reg_plot(w=3.0, h=4.6, center=(-2.2, 0.8, 0), r=0.03, fs=14, labels=False, tiny=True)
        plB, gB, pB = self.clf_plot(w=3.0, h=4.6, center=(2.4, 0.8, 0), r=0.03, fs=14, labels=False, tiny=True)
        qa = T("Which training\nexamples are\nclosest?", 28, CYAN).move_to([-2.2, 5.0, 0])
        qb = T("What probability\ndoes the fitted\nmodel assign?", 28, GREEN).move_to([2.4, 5.0, 0])
        xs, ys = R["Xr_tr"].area_m2.values, R["yr_tr"].values
        rg = VGroup(*[ring(plA.p(xs[k], ys[k]), GREEN, r=0.1, w=3) for k in R["nbr_idx"][:5]])
        pm = Square(0.22, color=PINK, fill_color=PINK, fill_opacity=1).move_to(plA.p(QUERY_REG["area_m2"], R["pred_knn"]))
        c0, cp, cd = R["_clf_final"]
        bl = boundary(plB, c0, cp, cd)
        st = Star(outer_radius=0.2, inner_radius=0.09, color=YELLOW, fill_opacity=1).move_to(
            plB.p(QUERY_CLF["distance_to_city_km"], QUERY_CLF["house_price_thousands_usd"]))
        ra = T(usd(R["pred_knn"]), 36, PINK).move_to([-2.2, -2.4, 0])
        rb = T(f"P = {R['prob_sold']:.2f}", 36, YELLOW).move_to([2.4, -2.4, 0])
        with self.voiceover(N["S10a"]) as tr:
            self.play(*self.wipe(), self.hdr("Recap"), self.cap("Same house, two kinds of answers", y=-5.0),
                      FadeIn(plA.group), FadeIn(dA), FadeIn(plB.group), FadeIn(gB), FadeIn(pB), FadeIn(qa), FadeIn(qb),
                      run_time=f(tr, 0.25))
            self.play(LaggedStart(*[Create(r) for r in rg], lag_ratio=0.5), Create(bl), run_time=f(tr, 0.35))
            self.play(FadeIn(pm), FadeIn(st), FadeIn(ra), FadeIn(rb), run_time=f(tr, 0.25))
        closing = T(textwrap.fill("Understand the data, understand the model, understand the prediction.", 28), 38, WHITE, bold=False)
        with self.voiceover(N["S10b"]) as tr:
            closing.move_to(UP * 0.5)
            self.play(*self.wipe(), FadeOut(self._cap), FadeIn(closing), run_time=f(tr, 0.3))
            self.play(closing.animate.set_color(CYAN), run_time=f(tr, 0.3))
        title = VGroup(T("KNN vs.", 96, CYAN), T("Logistic Regression", 60, WHITE),
                       T("Learn the Difference,", 40, YELLOW), T("Understand the Prediction", 40, YELLOW)
                       ).arrange(DOWN, buff=0.45).move_to(UP * 0.5)
        self._cap = None
        self.play(FadeOut(closing), FadeOut(self._hdr), FadeIn(title, scale=0.9), run_time=1.2)
        self.wait(2.5)
