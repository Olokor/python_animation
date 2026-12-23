"""Scene 4: build and train the model with Scikit-Learn."""
from common import *

FIT_CODE = '''from sklearn.linear_model import LinearRegression

# Create the model
model = LinearRegression()

# Train the model
model.fit(X, y)

# Examine the learned parameters
print("Coefficient:", model.coef_)
print("Intercept:", model.intercept_)'''

COEF_STR = "Coefficient: " + str(MODEL.coef_)
INTC_STR = "Intercept: " + str(MODEL.intercept_)


def span(code, a, b):
    return VGroup(*[code.code_lines[i] for i in range(a, b + 1)
                    if code.code_lines[i].width > 0])


def make_machine():
    """Glowing, layered 'processing system' with a pulsing core."""
    layers = VGroup()
    for i, (w, h, col) in enumerate([(3.8, 2.6, BLUE), (3.3, 2.2, PURPLE),
                                     (2.8, 1.8, CYAN)]):
        r = RoundedRectangle(width=w, height=h, corner_radius=0.3, color=col,
                             stroke_width=4, fill_color=col, fill_opacity=0.14)
        r.shift(UP * 0.16 * i + RIGHT * 0.12 * i)
        layers.add(r)
    core = Circle(radius=0.42, color=ORANGE, fill_color=ORANGE,
                  fill_opacity=0.95, stroke_width=0)
    halo1 = Circle(radius=0.6, color=ORANGE, stroke_width=6).set_stroke(opacity=0.35)
    halo2 = Circle(radius=0.8, color=ORANGE, stroke_width=12).set_stroke(opacity=0.15)
    ring = DashedVMobject(Circle(radius=1.0, color=CYAN, stroke_width=4),
                          num_dashes=22)
    core_grp = VGroup(halo2, halo1, core)
    mach = VGroup(layers, core_grp, ring)
    core_grp.move_to(layers[2].get_center())
    ring.move_to(layers[2].get_center())
    ring.add_updater(lambda m, dt: m.rotate(dt * 1.2))
    name = Text("LinearRegression()", font=MONO, font_size=26, color=CYAN)
    name.next_to(layers, DOWN, buff=0.35)
    return mach, core_grp, name, layers


class Scene4(TimedScene):
    SCENE_NAME = "scene4"

    def construct(self):
        code = code_panel(FIT_CODE, width=6.5)
        code.to_corner(UL, buff=0.4)
        self.play(FadeIn(code, shift=RIGHT * 0.3), run_time=1.2)

        # ---- import and create ---------------------------------------
        b_imp = SurroundingRectangle(span(code, 0, 0), color=CYAN, buff=0.05,
                                     stroke_width=3)
        self.wait_until("First, we import")
        self.play(Create(b_imp), run_time=0.8)
        self.wait(2.0)
        b_new = SurroundingRectangle(span(code, 3, 3), color=PURPLE, buff=0.05,
                                     stroke_width=3)
        mach, core_grp, name, layers = make_machine()
        mach_all = VGroup(mach, name).move_to(RIGHT * 3.9 + UP * 0.5)
        self.wait_until("Next, we create")
        self.play(ReplacementTransform(b_imp, b_new), run_time=0.7)
        self.play(FadeIn(layers, scale=0.8), FadeIn(core_grp), FadeIn(mach[2]),
                  Write(name), run_time=1.8)
        self.wait(1.2)

        # ---- fit: data flows into the machine --------------------------
        g_fit = glow(span(code, 6, 6), ORANGE, 0.06)
        self.wait_until("Then we call fit")
        self.play(FadeOut(b_new), FadeIn(g_fit), run_time=0.8)
        feed = VGroup(*[Dot(RIGHT * (0.3 + 0.9 * (i % 3)) + UP * (1.8 - 0.35 * (i // 3))
                            + UP * 0.2 * ((i * 7) % 5 - 2) * 0.3,
                            radius=0.08, color=CYAN) for i in range(15)])
        feed.shift(LEFT * 0.0)
        self.play(FadeIn(feed), run_time=0.6)
        target = core_grp.get_center()
        self.play(LaggedStart(*[d.animate.move_to(target).scale(0.3) for d in feed],
                              lag_ratio=0.12), run_time=3.0)
        self.play(FadeOut(feed),
                  core_grp.animate.scale(1.4).set_color(ORANGE),
                  run_time=0.5)
        self.play(core_grp.animate.scale(1 / 1.4), run_time=0.5)
        learn = label("learning the best line...", 26, ORANGE)
        learn.next_to(name, DOWN, buff=0.3)
        self.wait_until("This is where the learning")
        self.play(FadeIn(learn), Wiggle(core_grp, scale_value=1.2, rotation_angle=0.05),
                  run_time=1.5)
        self.wait(0.6)

        # ---- machine gives way to the scatter plot ---------------------
        ax, labs = make_axes()
        graph = VGroup(ax, labs).scale(0.7).move_to(RIGHT * 3.55 + DOWN * 0.45)
        dots = data_dots(ax)
        self.wait_until("The model analyzes")
        self.play(FadeOut(mach_all), FadeOut(learn), FadeOut(g_fit),
                  run_time=0.8)
        self.play(Create(ax), FadeIn(labs), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(d, scale=1.6) for d in dots],
                              lag_ratio=0.02), run_time=1.6)

        # ---- line adjusts; residuals; sum of squared residuals ----------
        m_t = ValueTracker(600)
        c_t = ValueTracker(120000)

        def fit_line():
            m, c = m_t.get_value(), c_t.get_value()
            return ax.plot(lambda x: (m * x + c) / 1000.0, x_range=[40, 250],
                           color=ORANGE, stroke_width=5)

        def residuals():
            m, c = m_t.get_value(), c_t.get_value()
            segs = VGroup()
            for xv, yv in zip(X_RAW, Y):
                segs.add(Line(ax.c2p(float(xv), float(yv) / 1000.0),
                              ax.c2p(float(xv), (m * float(xv) + c) / 1000.0),
                              color=PURPLE, stroke_width=2.2,
                              stroke_opacity=0.85))
            return segs

        def sse():
            m, c = m_t.get_value(), c_t.get_value()
            return float(np.sum((Y - (m * X_RAW + c)) ** 2))

        line = always_redraw(fit_line)
        res = always_redraw(residuals)
        sse_title = label("Sum of squared residuals", 26, TXT, BOLD)
        sse_note = label("(in billions)", 20, SOFT)
        sse_val = always_redraw(
            lambda: label("{:.1f}".format(sse() / 1e9), 54, ORANGE, BOLD))
        sse_box = VGroup(sse_title, sse_note, sse_val)
        sse_title.move_to(LEFT * 3.5 + DOWN * 2.2)
        sse_note.next_to(sse_title, DOWN, buff=0.1)
        sse_val.move_to(LEFT * 3.5 + DOWN * 3.2)
        sse_val.add_updater(lambda m: m.move_to(LEFT * 3.5 + DOWN * 3.2))

        res_tag = label("residual = actual - predicted", 28, PURPLE, BOLD)
        res_tag.move_to(RIGHT * 3.55 + UP * 3.3)

        self.wait_until("Watch the line")
        self.play(Create(line), run_time=1.2)
        self.wait_until("For every house")
        self.play(FadeIn(res), FadeIn(res_tag), run_time=1.4)
        self.wait_until("Training means")
        self.play(FadeIn(sse_title), FadeIn(sse_note), FadeIn(sse_val), run_time=1.2)
        self.wait_until("As the line moves")
        for m_v, c_v, t in [(1900, 20000, 2.0), (1200, 90000, 2.0),
                            (1650, 10000, 2.0)]:
            self.play(m_t.animate.set_value(m_v), c_t.animate.set_value(c_v),
                      run_time=t, rate_func=smooth)
        self.play(m_t.animate.set_value(COEF), c_t.animate.set_value(INTERCEPT),
                  run_time=3.0, rate_func=smooth)
        self.wait_until("That is the best-fit line")
        best = label("smallest possible: the best-fit line", 26, GREEN, BOLD)
        best.move_to(RIGHT * 3.55 + UP * 2.7)
        self.play(FadeIn(best, shift=DOWN * 0.2),
                  Flash(ax.c2p(150, (COEF * 150 + INTERCEPT) / 1000.0),
                        color=ORANGE, flash_radius=0.5), run_time=1.2)
        self.wait(1.5)

        # ---- reveal learned parameters ---------------------------------
        self.wait_until("Now we can look inside")
        g_print = glow(span(code, 9, 10), CYAN, 0.06)
        out_lines = VGroup(
            Text(COEF_STR, font=MONO, font_size=24, color=CYAN),
            Text(INTC_STR, font=MONO, font_size=24, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        out_panel = VGroup(
            RoundedRectangle(width=6.5, height=out_lines.height + 0.5,
                             corner_radius=0.15, color=SOFT, fill_color=PANEL,
                             fill_opacity=1, stroke_width=2),
            out_lines)
        out_lines.move_to(out_panel[0].get_center())
        out_panel.move_to(LEFT * 3.5 + DOWN * 2.6)
        self.play(FadeOut(sse_box), FadeOut(res_tag), FadeOut(best),
                  FadeOut(res), FadeIn(g_print), run_time=0.9)
        self.play(FadeIn(out_panel, shift=UP * 0.2), run_time=1.0)
        note_m = label("each extra sqm: +${:,.0f}".format(COEF), 28,
                       CYAN, BOLD)
        note_m.move_to(RIGHT * 3.55 + UP * 3.3)
        note_c = label("intercept: ${:,.0f}".format(INTERCEPT), 28,
                       GREEN, BOLD)
        note_c.move_to(RIGHT * 3.55 + UP * 2.7)
        self.wait_until("The coefficient is about")
        self.play(FadeIn(note_m, shift=DOWN * 0.2), run_time=0.9)
        self.wait_until("The intercept is about")
        self.play(FadeIn(note_c, shift=DOWN * 0.2), run_time=0.9)
        self.pad_to_end()
