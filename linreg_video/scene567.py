"""Scenes 5, 6 and 7: prediction, multiple features, conclusion."""
from common import *

NEW_CODE = '''new_house = np.array([[150]])

predicted_price = model.predict(new_house)

print("Predicted Price:", predicted_price[0])'''

MULTI_CODE = '''X_multi = np.column_stack((X.flatten(),
                           np.random.randint(1, 6, 100)))

print(X_multi.shape)
# (100, 2)'''


def span(code, a, b):
    return VGroup(*[code.code_lines[i] for i in range(a, b + 1)
                    if code.code_lines[i].width > 0])


def pill(text, color, size=24, w=None):
    t = Text(text, font=MONO, font_size=size, color=color)
    r = RoundedRectangle(width=(w or t.width + 0.5), height=t.height + 0.45,
                         corner_radius=0.2, color=color, fill_color=PANEL,
                         fill_opacity=1, stroke_width=3)
    t.move_to(r)
    return VGroup(r, t)


# =====================================================================
class Scene5(TimedScene):
    SCENE_NAME = "scene5"

    def construct(self):
        # ---- the new house -------------------------------------------
        house = make_house(1.7, ORANGE)
        house.move_to(RIGHT * 1.9 + UP * 3.0)
        tag = VGroup(label("New house", 28, SOFT),
                     label("150 sqm", 40, ORANGE, BOLD)).arrange(
                         DOWN, buff=0.1, aligned_edge=LEFT)
        tag.next_to(house, RIGHT, buff=0.4)
        self.play(FadeIn(house, shift=UP * 0.4, scale=0.8), run_time=1.3)
        self.wait_until("Let's imagine")
        self.play(Write(tag), run_time=1.2)

        self.wait_until("To ask the model")
        code = code_panel(NEW_CODE, width=6.4)
        code.to_corner(UL, buff=0.4)
        self.play(FadeIn(code, shift=RIGHT * 0.3), run_time=1.0)
        g1 = glow(span(code, 0, 0), ORANGE, 0.06)
        self.play(FadeIn(g1), run_time=0.6)
        self.wait(1.0)

        # ---- value enters the model ------------------------------------
        self.wait_until("We pass that value")
        model_pill = pill("model.predict()", CYAN, 24)
        model_pill.move_to(RIGHT * 3.8 + UP * 1.5)
        val = label("150", 40, ORANGE, BOLD).move_to(tag[1].get_center())
        self.play(FadeIn(model_pill, shift=LEFT * 0.3), run_time=0.8)
        g2 = glow(span(code, 2, 2), CYAN, 0.06)
        self.play(ReplacementTransform(g1, g2), run_time=0.6)
        self.play(val.animate.move_to(model_pill.get_center()).scale(0.4),
                  run_time=1.4)
        self.play(Flash(model_pill, color=CYAN, flash_radius=0.8),
                  model_pill.animate.scale(1.12), run_time=0.7)
        self.play(model_pill.animate.scale(1 / 1.12), FadeOut(val), run_time=0.4)

        # ---- scatterplot with the real fitted line ----------------------
        self.wait_until("On the graph")
        ax, labs = make_axes()
        graph = VGroup(ax, labs).scale(0.7).move_to(RIGHT * 3.55 + DOWN * 1.0)
        dots = data_dots(ax)
        line = line_on(ax, COEF, INTERCEPT, x0=40, x1=250)
        self.play(Create(ax), FadeIn(labs), run_time=1.0)
        self.play(FadeIn(dots), Create(line), run_time=1.6)

        self.wait_until("we find 150")
        px, py = 150.0, PRED_150 / 1000.0
        x_dot = Dot(ax.c2p(px, 0), radius=0.1, color=ORANGE)
        x_lbl = label("150 sqm", 22, ORANGE, BOLD).next_to(x_dot, UR, buff=0.08)
        self.play(FadeIn(x_dot, scale=2.0), Write(x_lbl), run_time=1.0)
        self.wait_until("travel up")
        vguide = DashedLine(ax.c2p(px, 0), ax.c2p(px, py), color=ORANGE,
                            stroke_width=4)
        on_line = Dot(ax.c2p(px, py), radius=0.12, color=ORANGE)
        self.play(Create(vguide), run_time=1.2)
        self.play(FadeIn(on_line, scale=2.0), Flash(on_line, color=ORANGE),
                  run_time=0.8)
        self.wait_until("and then across")
        hguide = DashedLine(ax.c2p(px, py), ax.c2p(0, py), color=PURPLE,
                            stroke_width=4)
        self.play(Create(hguide), run_time=1.2)
        self.wait_until("The line says")
        price_tag = label(money(PRED_150), 30, PURPLE, BOLD)
        price_tag.next_to(ax.c2p(0, py), UP, buff=0.12).shift(RIGHT * 1.05)
        price_bg = BackgroundRectangle(price_tag, color=BG, fill_opacity=0.85,
                                       buff=0.08)
        self.play(FadeIn(price_bg), Write(price_tag), run_time=1.0)
        self.wait(0.6)

        # ---- the arithmetic behind predict -------------------------------
        self.wait_until("Behind the scenes")
        calc = VGroup(label("slope x 150 + intercept", 22, SOFT),
                      label("{:,.0f} x 150 + {:,.0f} = {:,.0f}".format(COEF, INTERCEPT, PRED_150),
                            28, CYAN, BOLD)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        if calc.width > 5.8:
            calc.scale_to_fit_width(5.8)
        calc.to_corner(DL, buff=0.45)
        self.play(FadeIn(calc, shift=UP * 0.2), run_time=1.0)
        self.play(Indicate(calc[1], color=CYAN, scale_factor=1.05), run_time=1.0)
        # ---- output and result panel ---------------------------------
        self.wait_until("The prediction comes back")
        g3 = glow(span(code, 4, 4), PURPLE, 0.06)
        self.play(ReplacementTransform(g2, g3), run_time=0.6)
        out = Text("Predicted Price: " + str(PRED_150), font=MONO,
                   font_size=20, color=PURPLE)
        out_box = VGroup(
            RoundedRectangle(width=6.4, height=0.75, corner_radius=0.12,
                             color=SOFT, fill_color=PANEL, fill_opacity=1,
                             stroke_width=2), out)
        out.move_to(out_box[0])
        out_box.next_to(code, DOWN, buff=0.3).align_to(code, LEFT)
        self.play(FadeIn(out_box, shift=UP * 0.15), run_time=0.9)

        self.wait_until("Remember, predictions")
        r1 = VGroup(label("HOUSE SIZE:", 28, SOFT, BOLD),
                    label("150 sqm", 34, ORANGE, BOLD)).arrange(RIGHT, buff=0.3)
        r2 = VGroup(label("PREDICTED PRICE:", 28, SOFT, BOLD),
                    label(money(PRED_150), 40, PURPLE, BOLD)).arrange(RIGHT, buff=0.3)
        rows = VGroup(r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        if rows.width > 5.8:  # keep the panel clear of the graph's y-axis labels
            rows.scale_to_fit_width(5.8)
        panel = RoundedRectangle(width=rows.width + 0.7, height=rows.height + 0.6,
                                 corner_radius=0.2, color=PURPLE, fill_color=PANEL,
                                 fill_opacity=1, stroke_width=3)
        result = VGroup(panel, rows)
        rows.move_to(panel)
        result.next_to(out_box, DOWN, buff=0.3).align_to(code, LEFT)
        self.play(FadeIn(result, shift=UP * 0.2), run_time=1.0)
        self.wait(0.6)
        note = label("An estimate, not a guaranteed selling price", 22, ORANGE)
        note.next_to(result, DOWN, buff=0.2).align_to(code, LEFT)
        self.play(FadeIn(note), run_time=0.8)
        self.pad_to_end()


# =====================================================================
class Scene6(TimedScene):
    SCENE_NAME = "scene6"

    def construct(self):
        head = label("Multiple features", 40, CYAN, BOLD).to_edge(UP, buff=0.4)
        self.play(FadeIn(head, shift=DOWN * 0.2), run_time=0.8)

        code = code_panel(MULTI_CODE, width=7.3)
        code.to_corner(UL, buff=0.45).shift(DOWN * 0.9)
        self.play(FadeIn(code, shift=RIGHT * 0.3), run_time=1.0)

        # real matrix values
        n = 5
        c1 = VGroup(*[label(str(int(X_RAW[i])), 32, CYAN, BOLD) for i in range(n)],
                    MathTex(r"\vdots", color=SOFT, font_size=44))
        c2 = VGroup(*[label(str(int(BEDROOMS[i])), 32, PURPLE, BOLD)
                      for i in range(n)],
                    MathTex(r"\vdots", color=SOFT, font_size=44))
        for c in (c1, c2):
            c.arrange(DOWN, buff=0.3)
        cols = VGroup(c1, c2).arrange(RIGHT, buff=1.1)
        for i in range(n + 1):
            c2[i].set_y(c1[i].get_y())
        cols.move_to(RIGHT * 4.3 + DOWN * 0.7)

        h1 = label("Size", 26, CYAN, BOLD).next_to(c1, UP, buff=0.35)
        h2 = label("Bedrooms", 26, PURPLE, BOLD).next_to(c2, UP, buff=0.35)
        h1.set_x(c1.get_x())
        h2.set_x(c2.get_x())
        top = cols.get_top()[1] + 0.2
        bot = cols.get_bottom()[1] - 0.2
        lx = cols.get_left()[0] - 0.4
        rx = cols.get_right()[0] + 0.4
        brk = VGroup(
            Line([lx, top, 0], [lx, bot, 0]), Line([lx, top, 0], [lx + 0.2, top, 0]),
            Line([lx, bot, 0], [lx + 0.2, bot, 0]),
            Line([rx, top, 0], [rx, bot, 0]), Line([rx, top, 0], [rx - 0.2, top, 0]),
            Line([rx, bot, 0], [rx - 0.2, bot, 0]),
        ).set_color(ORANGE).set_stroke(width=4)

        self.wait_until("We could also include")
        self.play(Create(brk), run_time=1.0)
        self.play(FadeIn(c1, shift=DOWN * 0.2), FadeIn(h1), run_time=1.0)
        self.wait_until("the number of bedrooms")
        self.play(FadeIn(c2, shift=DOWN * 0.2), FadeIn(h2), run_time=1.0)

        self.wait_until("In that case")
        rows_lbl = label("rows: individual houses", 26, ORANGE)
        rows_lbl.next_to(code, DOWN, buff=0.5).align_to(code, LEFT)
        cols_lbl = label("columns: size and bedrooms", 26, ORANGE)
        cols_lbl.next_to(rows_lbl, DOWN, buff=0.2).align_to(code, LEFT)
        self.play(FadeIn(rows_lbl, shift=RIGHT * 0.2), run_time=0.8)
        self.play(FadeIn(cols_lbl, shift=RIGHT * 0.2), run_time=0.8)
        self.wait_until("Here, X_multi now has")
        shape = label("X_multi.shape = (100, 2)", 28, GREEN, BOLD)
        shape.next_to(cols_lbl, DOWN, buff=0.35).align_to(code, LEFT)
        self.play(Write(shape), run_time=1.0)

        self.wait_until("A multiple linear")
        eq = MathTex(r"\hat{y}", "=", "m_1", "x_1", "+", "m_2", "x_2", "+", "c",
                     font_size=56)
        eq[0].set_color(ORANGE)
        eq[2].set_color(CYAN)
        eq[3].set_color(CYAN)
        eq[5].set_color(PURPLE)
        eq[6].set_color(PURPLE)
        eq[8].set_color(GREEN)
        eq.move_to(RIGHT * 4.0 + DOWN * 3.25)
        self.play(Write(eq), run_time=1.8)
        self.play(Indicate(VGroup(eq[2], eq[3]), color=CYAN),
                  Indicate(VGroup(eq[5], eq[6]), color=PURPLE), run_time=1.4)
        self.pad_to_end()


# =====================================================================
class Scene7(TimedScene):
    SCENE_NAME = "scene7"

    def construct(self):
        steps = [("NumPy", "np.random", CYAN),
                 ("Dataset", "X, y", BLUE),
                 ("Feature\nMatrix", "reshape(-1, 1)", PURPLE),
                 ("Linear\nRegression", "model.fit()", ORANGE),
                 ("Prediction", "model.predict()", GREEN)]
        boxes = VGroup()
        for name, code_txt, col in steps:
            t = Text(name, font=SANS, font_size=22, color=TXT, weight=BOLD,
                     line_spacing=0.8)
            r = RoundedRectangle(width=2.3, height=1.35, corner_radius=0.2,
                                 color=col, fill_color=PANEL, fill_opacity=1,
                                 stroke_width=4)
            t.move_to(r)
            c = Text(code_txt, font=MONO, font_size=17, color=col)
            c.next_to(r, DOWN, buff=0.2)
            boxes.add(VGroup(r, t, c))
        boxes.arrange(RIGHT, buff=0.55).move_to(UP * 0.4)
        if boxes.width > 13.4:
            boxes.scale_to_fit_width(13.4)
        arrows = VGroup(*[Arrow(boxes[i][0].get_right(), boxes[i + 1][0].get_left(),
                                buff=0.08, color=SOFT, stroke_width=4,
                                max_tip_length_to_length_ratio=0.5)
                          for i in range(4)])
        head = label("The complete pipeline", 36, SOFT, BOLD).to_edge(UP, buff=0.7)
        self.play(FadeIn(head), run_time=0.6)
        step_cues = [self.cue("generated data"), self.cue("visualized"),
                     (self.cue("visualized") + self.cue("trained a real")) / 2,
                     self.cue("trained a real"), self.cue("used it to predict")]
        for i in range(5):
            self.wait_until(step_cues[i])
            anims = [FadeIn(boxes[i], shift=UP * 0.25)]
            if i > 0:
                anims.append(GrowArrow(arrows[i - 1]))
            self.play(*anims, run_time=1.0)
        self.wait_until("This is one of")
        # animate the whole box group so its outline never covers its label
        self.play(LaggedStart(*[Indicate(b, color=b[0].get_color(),
                                         scale_factor=1.08) for b in boxes],
                              lag_ratio=0.25), run_time=2.0)
        self.wait(0.6)

        # ---- brand and subscribe ------------------------------------------
        self.wait_until("Subscribe to The Code")
        pipeline = VGroup(boxes, arrows)
        self.play(pipeline.animate.scale(0.55).to_edge(UP, buff=0.5),
                  FadeOut(head), run_time=1.2)
        brand = label("THE CODE ARTIST", 72, TXT, BOLD)
        brand.set_color_by_gradient(CYAN, PURPLE, ORANGE)
        brand.move_to(UP * 0.0)
        tagline = label("Complex programming concepts, made visual", 28, SOFT)
        tagline.next_to(brand, DOWN, buff=0.3)
        self.play(Write(brand), run_time=1.6)
        self.play(FadeIn(tagline, shift=UP * 0.2), run_time=0.8)

        self.wait_until("where we turn")
        btn_bg = RoundedRectangle(width=5.4, height=1.0, corner_radius=0.5,
                                  color="#EF4444", fill_color="#EF4444",
                                  fill_opacity=1, stroke_width=0)
        play_icon = Triangle(color=WHITE, fill_color=WHITE, fill_opacity=1,
                             stroke_width=0).scale(0.2).rotate(-PI / 2)
        btn_txt = label("SUBSCRIBE", 34, WHITE, BOLD)
        grp = VGroup(play_icon, btn_txt).arrange(RIGHT, buff=0.3)
        btn = VGroup(btn_bg, grp)
        grp.move_to(btn_bg)
        btn.move_to(DOWN * 2.5)
        self.play(FadeIn(btn, shift=UP * 0.3), run_time=0.8)
        self.play(btn.animate.scale(0.92), run_time=0.15)
        self.play(btn.animate.scale(1 / 0.92), run_time=0.15)
        done_bg = btn_bg.copy().set_fill(SOFT, 1).set_stroke(width=0)
        done_txt = label("SUBSCRIBED", 32, "#0B1020", BOLD)
        check = VGroup(Line(ORIGIN, DR * 0.18), Line(DR * 0.18, UR * 0.38 + DR * 0.18))
        check.set_color("#0B1020").set_stroke(width=6)
        done_grp = VGroup(check, done_txt).arrange(RIGHT, buff=0.3)
        done_grp.move_to(btn_bg)
        self.play(Transform(btn_bg, done_bg), FadeOut(grp),
                  FadeIn(done_grp), Flash(btn_bg, color=CYAN, flash_radius=1.2),
                  run_time=0.9)
        self.pad_to_end()
