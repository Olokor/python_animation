"""
Episode 4 - Observer, Strategy & Command Design Patterns Explained (Python and Java)
Playlist: The Art of Writing Better Code: Design Patterns from Zero

Render (from the design_patterns_course folder):

    manim -pqh observer_strategy_command_video.py ObserverStrategyCommand

All source text in this file is plain ASCII on purpose.
"""

import os
from contextlib import contextmanager

import numpy as np
from manim import *
from manim_voiceover import VoiceoverScene

import code_samples as cs
from edge_tts_service import EdgeTTSService, StructureTestService

# ---------------------------------------------------------------- palette ---
NAVY = "#0B1230"
PANEL = "#141C44"
C_BLUE = "#4DA3FF"
C_GREEN = "#4CD964"
C_ORANGE = "#FF9F43"
C_PURPLE = "#B07CFF"
C_RED = "#FF5C5C"
C_WHITE = "#FFFFFF"
C_GRAY = "#8892B0"
C_YELLOW = "#FFD84D"

MONO = "Consolas" if os.name == "nt" else "DejaVu Sans Mono"

TEST_MODE = os.environ.get("DP_STRUCTURE_TEST") == "1"
FRAME_DIR = os.environ.get("DP_FRAME_DIR")


# ---------------------------------------------------------------- helpers ---
def mk_text(s, size=28, color=C_WHITE, mono=False, **kw):
    if mono:
        kw["font"] = MONO
    return Text(s, font_size=size, color=color, **kw)


def mk_box(label, color, w=2.8, h=0.9, fs=24, mono=False, fill=0.22):
    """Rounded class/object box with a centred label."""
    rect = RoundedRectangle(
        corner_radius=0.15, width=w, height=h, color=color,
        fill_color=color, fill_opacity=fill, stroke_width=3,
    )
    txt = mk_text(label, fs, C_WHITE, mono=mono)
    if txt.width > w - 0.3:
        txt.scale_to_fit_width(w - 0.3)
    txt.move_to(rect)
    return VGroup(rect, txt)


def mk_display(name, color, value, w=3.2, h=1.15):
    """Box with a name and a value line. Index 1 = name, 2 = value."""
    rect = RoundedRectangle(
        corner_radius=0.15, width=w, height=h, color=color,
        fill_color=color, fill_opacity=0.22, stroke_width=3,
    )
    name_t = mk_text(name, 21, C_WHITE).move_to(rect.get_center() + UP * 0.24)
    val_t = mk_text(value, 26, C_YELLOW).move_to(rect.get_center() + DOWN * 0.26)
    return VGroup(rect, name_t, val_t)


def _bbox_edge(m, d):
    """Point where a ray from the centre of m in direction d leaves its bounding box."""
    hw, hh = m.width / 2, m.height / 2
    tx = hw / abs(d[0]) if abs(d[0]) > 1e-6 else 1e9
    ty = hh / abs(d[1]) if abs(d[1]) > 1e-6 else 1e9
    return m.get_center() + d * min(tx, ty)


def edge_points(a, b):
    d = b.get_center() - a.get_center()
    d = d / np.linalg.norm(d)
    return _bbox_edge(a, d), _bbox_edge(b, -d)


def link(a, b, color=C_WHITE, sw=4, tip=0.2):
    s, e = edge_points(a, b)
    return Arrow(
        s, e, buff=0.04, color=color, stroke_width=sw, tip_length=tip,
        max_tip_length_to_length_ratio=0.3,
    )


def make_code(src, lang, max_w=12.2, max_h=5.0, max_scale=1.25):
    code = Code(
        code_string=src.strip("\n"),
        language=lang,
        background="rectangle",
        add_line_numbers=False,
        formatter_style="monokai",
        paragraph_config={"font": MONO},
    )
    scale = min(max_w / code.width, max_h / code.height, max_scale)
    code.scale(scale)
    return code


def hl_rect(code, a, b):
    lines = VGroup(*[code.code_lines[i] for i in range(a, b + 1)])
    r = SurroundingRectangle(lines, color=C_YELLOW, buff=0.07, stroke_width=3, corner_radius=0.06)
    r.set_fill(C_YELLOW, 0.12)
    return r


def lang_tag(lang):
    color = C_BLUE if lang == "Python" else C_ORANGE
    return mk_box(lang, color, w=1.9, h=0.6, fs=22)


def out_panel(text, color=C_GREEN, fs=22):
    lines = VGroup(*[mk_text(t, fs, C_WHITE, mono=True) for t in text.split("\n")])
    lines.arrange(DOWN, aligned_edge=LEFT, buff=0.16)
    rect = RoundedRectangle(
        corner_radius=0.12, width=lines.width + 0.6, height=lines.height + 0.9,
        color=color, fill_color="#06210F", fill_opacity=0.9, stroke_width=3,
    )
    head = mk_text("Output", 20, color).move_to(rect.get_top() + DOWN * 0.3)
    lines.next_to(head, DOWN, buff=0.2).align_to(rect, LEFT).shift(RIGHT * 0.3)
    return VGroup(rect, head, lines)


def chip_row(items, color, fs=22, w=3.6, h=0.85, per_row=3):
    boxes = [mk_box(t, color, w=w, h=h, fs=fs) for t in items]
    g = VGroup(*boxes).arrange_in_grid(
        rows=(len(items) + per_row - 1) // per_row, cols=per_row, buff=(0.4, 0.4)
    )
    return g


# ------------------------------------------------------------------ scene ---
class ObserverStrategyCommand(VoiceoverScene):
    # ----------------------------------------------------------- plumbing --
    def construct(self):
        self.camera.background_color = NAVY
        self.frame_no = 0
        if TEST_MODE:
            self.set_speech_service(StructureTestService())
        else:
            self.set_speech_service(
                EdgeTTSService(voice="en-US-GuyNeural", rate="+5%", volume="+0%")
            )

        self.hook()
        self.observer()
        self.strategy()
        self.command()
        self.comparison()
        self.knowledge_check()
        self.closing()

    @contextmanager
    def say(self, text):
        with self.voiceover(text=text) as tr:
            yield tr
        self.audit(text[:28])

    def run(self, tr, *anims, t=1.0, **kw):
        rem = tr.get_remaining_duration()
        self.play(*anims, run_time=max(0.05, min(t, rem)), **kw)

    def audit(self, label):
        """Test helper: report mobjects that leave the frame, optionally save a frame."""
        if not TEST_MODE:
            return
        half_w = config.frame_width / 2 + 0.02
        half_h = config.frame_height / 2 + 0.02
        for m in self.mobjects:
            if m.width == 0 and m.height == 0:
                continue
            if (m.get_left()[0] < -half_w or m.get_right()[0] > half_w
                    or m.get_top()[1] > half_h or m.get_bottom()[1] < -half_h):
                print("OUT OF FRAME [%s] %s" % (label, type(m).__name__))
        self.frame_no += 1
        if FRAME_DIR:
            os.makedirs(FRAME_DIR, exist_ok=True)
            safe = "".join(c if c.isalnum() else "_" for c in label)
            self.camera.get_image().save(
                os.path.join(FRAME_DIR, "%03d_%s.png" % (self.frame_no, safe))
            )

    def clear(self, t=0.6):
        if self.mobjects:
            for m in self.mobjects:
                m.clear_updaters()
            self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=t)

    def heading(self, text, color):
        h = mk_text(text, 34, color).to_edge(UP, buff=0.35)
        return h

    def fan(self, tr, src, dsts, color=C_PURPLE, t=0.9, label=None):
        """Send one dot from src to every dst at the same time."""
        dots, anims = [], []
        for d in dsts:
            s, e = edge_points(src, d)
            dot = Dot(s, radius=0.13, color=color)
            dots.append(dot)
            anims.append(dot.animate.move_to(e))
        self.add(*dots)
        lab = None
        if label:
            lab = mk_text(label, 20, color, mono=True).next_to(src, UP, buff=0.15)
            self.add(lab)
        self.run(tr, *anims, t=t)
        self.remove(*dots)
        if lab is not None:
            self.remove(lab)

    def section_card(self, kicker, name, color, line, narration):
        k = mk_text(kicker, 30, C_GRAY)
        n = mk_text(name, 80, color, weight=BOLD)
        s = mk_text(line, 32, C_WHITE)
        g = VGroup(k, n, s).arrange(DOWN, buff=0.4)
        with self.say(narration) as tr:
            self.run(tr, FadeIn(g, shift=UP * 0.3), t=0.9)
        self.clear()

    def show_code(self, tr, code, lang, t=0.8):
        tag = lang_tag(lang).to_corner(UR, buff=0.35)
        self.run(tr, FadeIn(code), FadeIn(tag), t=t)
        return tag

    def move_hl(self, tr, code, cur, a, b, t=0.6):
        new = hl_rect(code, a, b)
        if cur is None:
            self.run(tr, FadeIn(new), t=t)
        else:
            self.run(tr, Transform(cur, new), t=t)
        return cur if cur is not None else new

    def swap(self, old, new, t=0.6):
        self.play(FadeOut(old), FadeIn(new), run_time=t)

    # =====================================================================
    # HOOK
    # =====================================================================
    def hook(self):
        # --- scene 1: phone notification --------------------------------
        phone = RoundedRectangle(
            corner_radius=0.3, width=1.9, height=3.3, color=C_BLUE,
            fill_color=C_BLUE, fill_opacity=0.18, stroke_width=4,
        ).move_to(LEFT * 4.2)
        phone_lbl = mk_text("Phone", 24).move_to(phone.get_center() + DOWN * 1.0)
        bell = VGroup(
            Circle(radius=0.42, color=C_PURPLE, fill_color=C_PURPLE, fill_opacity=0.5),
            mk_text("!", 40, C_WHITE),
        ).move_to(phone.get_center() + UP * 0.55)
        phone_g = VGroup(phone, phone_lbl, bell)
        apps = VGroup(*[mk_box(n, C_PURPLE, w=2.6, h=0.95, fs=26) for n in ("Chat", "Mail", "News")])
        apps.arrange(DOWN, buff=0.5).move_to(RIGHT * 3.2)

        with self.say("How does your phone notify several apps when something changes?") as tr:
            self.run(tr, FadeIn(phone_g), FadeIn(apps), t=1.0)
            self.run(tr, Indicate(bell, color=C_YELLOW, scale_factor=1.3), t=0.8)
            self.fan(tr, phone, list(apps), C_PURPLE, t=0.9)
            self.run(
                tr,
                *[a[0].animate.set_fill(C_GREEN, 0.45).set_stroke(C_GREEN) for a in apps],
                t=0.6,
            )
        self.clear()

        # --- scene 2: route switch --------------------------------------
        a_pt = Dot(LEFT * 4.5, radius=0.2, color=C_BLUE)
        b_pt = Dot(RIGHT * 4.5, radius=0.2, color=C_GREEN)
        a_lbl = mk_text("You", 24).next_to(a_pt, DOWN, buff=0.25)
        b_lbl = mk_text("Airport", 24).next_to(b_pt, DOWN, buff=0.25)
        fast = ArcBetweenPoints(a_pt.get_center(), b_pt.get_center(), angle=-TAU / 5, color=C_ORANGE, stroke_width=8)
        short = Line(a_pt.get_center(), b_pt.get_center(), color=C_ORANGE, stroke_width=8)
        fast_lbl = mk_text("Fastest route", 28, C_ORANGE).move_to(UP * 2.2)
        short_lbl = mk_text("Shortest route", 28, C_ORANGE).move_to(UP * 2.2)
        app_box = mk_box("Navigation app", C_BLUE, w=3.6, h=0.9, fs=26).move_to(DOWN * 2.6)

        with self.say("How can a navigation app switch between different routes without rewriting everything?") as tr:
            self.run(tr, FadeIn(a_pt), FadeIn(b_pt), FadeIn(a_lbl), FadeIn(b_lbl), FadeIn(app_box), t=0.8)
            self.run(tr, Create(fast), FadeIn(fast_lbl), t=1.2)
            self.run(tr, ReplacementTransform(fast, short), ReplacementTransform(fast_lbl, short_lbl), t=1.2)
            self.run(tr, Indicate(app_box, color=C_YELLOW), t=0.7)
        self.clear()

        # --- scene 3: undo ----------------------------------------------
        bulb = Circle(radius=0.9, color=C_GRAY, fill_color=C_GRAY, fill_opacity=0.35, stroke_width=5).move_to(LEFT * 3.5)
        bulb_lbl = mk_text("Light: OFF", 28).next_to(bulb, DOWN, buff=0.35)
        action = mk_box("Action as an object", C_ORANGE, w=3.8, h=0.95, fs=24).move_to(UP * 1.6 + RIGHT * 1.0)
        undo_btn = mk_box("Undo", C_ORANGE, w=2.2, h=0.9, fs=28).move_to(DOWN * 1.2 + RIGHT * 3.2)
        undo_arrow = CurvedArrow(
            undo_btn.get_left() + LEFT * 0.05, bulb.get_right() + RIGHT * 0.05,
            angle=TAU / 6, color=C_ORANGE, stroke_width=5,
        )

        with self.say("And what if you could turn an action into an object that you can save, queue, or undo?") as tr:
            self.run(tr, FadeIn(bulb), FadeIn(bulb_lbl), FadeIn(undo_btn), t=0.8)
            self.run(
                tr,
                FadeIn(action, shift=DOWN * 0.3),
                bulb.animate.set_fill(C_YELLOW, 0.85).set_stroke(C_YELLOW),
                Transform(bulb_lbl, mk_text("Light: ON", 28).move_to(bulb_lbl)),
                t=1.2,
            )
            self.run(tr, Indicate(undo_btn, color=C_YELLOW), Create(undo_arrow), t=0.9)
            self.run(
                tr,
                bulb.animate.set_fill(C_GRAY, 0.35).set_stroke(C_GRAY),
                Transform(bulb_lbl, mk_text("Light: OFF", 28).move_to(bulb_lbl)),
                t=1.0,
            )
        self.clear()

        # --- reveal ------------------------------------------------------
        title = mk_text("Three patterns", 40).to_edge(UP, buff=0.6)
        r1 = mk_box("Observer", C_PURPLE, w=3.8, h=1.3, fs=36)
        r2 = mk_box("Strategy", C_ORANGE, w=3.8, h=1.3, fs=36)
        r3 = mk_box("Command", C_ORANGE, w=3.8, h=1.3, fs=36)
        row = VGroup(r1, r2, r3).arrange(RIGHT, buff=0.5).move_to(UP * 0.4)
        s1 = mk_text("React to events", 26, C_PURPLE).next_to(r1, DOWN, buff=0.4)
        s2 = mk_text("Change behavior", 26, C_ORANGE).next_to(r2, DOWN, buff=0.4)
        s3 = mk_text("Manage actions", 26, C_ORANGE).next_to(r3, DOWN, buff=0.4)

        with self.say("Meet Observer, Strategy, and Command.") as tr:
            self.run(tr, FadeIn(title), LaggedStart(FadeIn(r1, shift=UP * 0.3), FadeIn(r2, shift=UP * 0.3), FadeIn(r3, shift=UP * 0.3), lag_ratio=0.4), t=1.6)
        with self.say(
            "These three patterns help your software react to events, change behavior flexibly, "
            "and manage actions cleanly. For each one, we start with an everyday picture, then "
            "look at the problem it solves, and finally read working code in both Python and Java."
        ) as tr:
            self.run(tr, FadeIn(s1), t=1.0)
            self.run(tr, FadeIn(s2), t=1.0)
            self.run(tr, FadeIn(s3), t=1.0)
        self.clear()

        t1 = mk_text("Observer, Strategy & Command", 54, C_WHITE, weight=BOLD)
        t2 = mk_text("Design Patterns Explained - Python and Java", 32, C_BLUE)
        t3 = mk_text("Episode 4  |  The Art of Writing Better Code", 26, C_GRAY)
        tg = VGroup(t1, t2, t3).arrange(DOWN, buff=0.4)
        with self.say(
            "This is Episode 4 of The Art of Writing Better Code. In earlier episodes we looked at "
            "ways to create objects and ways to structure them. Today we focus on behavior."
        ) as tr:
            self.run(tr, FadeIn(tg, shift=UP * 0.3), t=1.0)
        self.clear()

    # =====================================================================
    # OBSERVER
    # =====================================================================
    def observer(self):
        self.section_card(
            "Pattern 1", "Observer", C_PURPLE, "Tell the interested objects",
            "Pattern one: Observer.",
        )

        # ---- analogy ------------------------------------------------------
        head = self.heading("Analogy: a group chat", C_PURPLE)
        sender = VGroup(
            Circle(radius=0.75, color=C_BLUE, fill_color=C_BLUE, fill_opacity=0.3, stroke_width=4),
            mk_text("Sender", 22),
        ).move_to(LEFT * 4.3 + UP * 0.3)
        members = VGroup(*[
            VGroup(
                Circle(radius=0.55, color=C_PURPLE, fill_color=C_PURPLE, fill_opacity=0.3, stroke_width=4),
                mk_text(n, 20),
            )
            for n in ("Ada", "Ben", "Cy", "Dee")
        ]).arrange_in_grid(rows=2, cols=2, buff=(1.1, 0.8)).move_to(RIGHT * 3.4 + UP * 0.3)
        group_box = SurroundingRectangle(members, color=C_PURPLE, buff=0.4, corner_radius=0.2, stroke_width=2)
        group_lbl = mk_text("Group chat", 22, C_PURPLE).next_to(group_box, UP, buff=0.15)

        with self.say(
            "Imagine a group chat. When someone sends a message, every member of the group "
            "gets a notification."
        ) as tr:
            self.run(tr, FadeIn(head), FadeIn(sender), FadeIn(members), FadeIn(group_box), FadeIn(group_lbl), t=1.2)
            self.fan(tr, sender, list(members), C_PURPLE, t=1.0, label="message")
            self.run(tr, *[m[0].animate.set_fill(C_GREEN, 0.5).set_stroke(C_GREEN) for m in members], t=0.6)

        with self.say(
            "The sender does not message each person one by one, and does not need to know what "
            "each person does with the message. The message is sent once, and everyone who "
            "subscribed hears about it."
        ) as tr:
            self.run(tr, Indicate(sender, color=C_YELLOW), t=1.2)
            self.run(tr, *[Indicate(m, color=C_YELLOW, scale_factor=1.15) for m in members], t=1.5)

        core = VGroup(
            mk_text("One object changes state,", 30),
            mk_text("and its registered observers are notified.", 30),
        ).arrange(DOWN, buff=0.15)
        core_box = SurroundingRectangle(core, color=C_PURPLE, buff=0.3, corner_radius=0.15, stroke_width=3)
        core_g = VGroup(core_box, core).move_to(DOWN * 2.8)
        with self.say(
            "That is the Observer pattern. It defines a one-to-many relationship. When one object "
            "changes state, all of its registered observers are notified."
        ) as tr:
            self.run(tr, FadeIn(core_g, shift=UP * 0.2), t=1.2)
        self.clear()

        # ---- problem ------------------------------------------------------
        head = self.heading("The problem: direct calls", C_RED)
        station = mk_box("WeatherStation", C_BLUE, w=3.3, h=1.0, fs=26, mono=True).move_to(LEFT * 4.3 + UP * 0.9)
        d_phone = mk_box("Phone Display", C_BLUE, w=3.2, h=0.85, fs=22).move_to(RIGHT * 3.6 + UP * 2.1)
        d_desk = mk_box("Desktop Display", C_BLUE, w=3.2, h=0.85, fs=22).move_to(RIGHT * 3.6 + UP * 0.8)
        d_tv = mk_box("TV Display", C_BLUE, w=3.2, h=0.85, fs=22).move_to(RIGHT * 3.6 + DOWN * 0.5)
        d_watch = mk_box("Watch Display", C_BLUE, w=3.2, h=0.85, fs=22).move_to(RIGHT * 3.6 + DOWN * 1.8)
        displays = [d_phone, d_desk, d_tv]
        arrows = [link(station, d, C_RED, sw=3) for d in displays]
        arrow_w = link(station, d_watch, C_RED, sw=3)
        calls = VGroup(*[
            mk_text(s, 20, C_WHITE, mono=True)
            for s in ("phone.update()", "desktop.update()", "tv.update()")
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(station, DOWN, buff=0.4).align_to(station, LEFT)
        calls_box = SurroundingRectangle(calls, color=C_GRAY, buff=0.18, corner_radius=0.1, stroke_width=2)
        new_call = mk_text("watch.update()", 20, C_RED, mono=True)

        with self.say(
            "Let us see why this pattern exists. Here is a weather station. Whenever the temperature "
            "changes, it must update a phone display, a desktop display, and a TV display."
        ) as tr:
            self.run(tr, FadeIn(head), FadeIn(station), t=0.8)
            self.run(tr, LaggedStart(*[FadeIn(d, shift=LEFT * 0.3) for d in displays], lag_ratio=0.3), t=1.4)
        with self.say(
            "The simple approach is for the station to call each display directly. It has to know "
            "every display, and it has to call each one by name."
        ) as tr:
            self.run(tr, *[GrowArrow(a) for a in arrows], FadeIn(calls_box), FadeIn(calls), t=1.4)
            self.fan(tr, station, displays, C_RED, t=1.2)
        new_call.next_to(calls, DOWN, buff=0.15).align_to(calls, LEFT)
        calls_box_new = SurroundingRectangle(VGroup(calls, new_call), color=C_RED, buff=0.18, corner_radius=0.1, stroke_width=2)
        warn = mk_text("Too many direct dependencies.", 32, C_RED).move_to(DOWN * 3.3)
        with self.say(
            "That works, until a new device shows up. Now the station must be edited to know about a "
            "fourth display. Every new display means changing the station again. The station is "
            "tangled up with every single display. Too many direct dependencies."
        ) as tr:
            self.run(tr, FadeIn(d_watch, shift=LEFT * 0.3), GrowArrow(arrow_w), t=1.2)
            self.run(tr, FadeIn(new_call), Transform(calls_box, calls_box_new), t=1.0)
            self.run(tr, FadeIn(warn, shift=UP * 0.2), t=1.0)
            self.run(tr, Indicate(station, color=C_RED), t=1.0)
        self.clear()

        # ---- observer introduced -----------------------------------------
        head = self.heading("Observer: subscribe, notify, update", C_PURPLE)
        station = mk_display("WeatherStation", C_PURPLE, "24 C", w=3.3, h=1.3).move_to(LEFT * 4.3 + UP * 0.4)
        d_phone = mk_display("Phone Display", C_BLUE, "24 C").move_to(RIGHT * 3.6 + UP * 1.9)
        d_desk = mk_display("Desktop Display", C_BLUE, "24 C").move_to(RIGHT * 3.6 + UP * 0.35)
        d_tv = mk_display("TV Display", C_BLUE, "24 C").move_to(RIGHT * 3.6 + DOWN * 1.2)
        displays = [d_phone, d_desk, d_tv]
        sub_arrows = [link(d, station, C_PURPLE, sw=3) for d in displays]
        sub_lbl = mk_text("subscribe()", 22, C_PURPLE, mono=True).move_to(LEFT * 0.4 + UP * 2.2)
        caption = mk_text("Subscribe -> Notify -> Update", 34, C_WHITE).move_to(DOWN * 3.3)

        with self.say(
            "Observer fixes this by flipping the relationship. The weather station keeps a list of "
            "subscribers, and it does not care who they are."
        ) as tr:
            self.run(tr, FadeIn(head), FadeIn(station), t=0.8)
            self.run(tr, LaggedStart(*[FadeIn(d, shift=LEFT * 0.3) for d in displays], lag_ratio=0.3), t=1.4)
        with self.say(
            "Each display subscribes itself to the station. From now on, the station only needs to "
            "know that it has some observers."
        ) as tr:
            self.run(tr, FadeIn(sub_lbl), t=0.5)
            self.run(tr, LaggedStart(*[GrowArrow(a) for a in sub_arrows], lag_ratio=0.35), t=1.8)
        with self.say(
            "Now the temperature changes from twenty-four to twenty-nine degrees Celsius. The "
            "station sends one notification, and every subscribed display updates."
        ) as tr:
            self.run(tr, Transform(station[2], mk_text("29 C", 26, C_YELLOW).move_to(station[2])), t=0.8)
            self.fan(tr, station, displays, C_PURPLE, t=1.0, label="update(29)")
            self.run(
                tr,
                *[Transform(d[2], mk_text("29 C", 26, C_GREEN).move_to(d[2])) for d in displays],
                t=0.8,
            )
        with self.say(
            "Suppose the TV display unsubscribes. When the temperature changes again, only the phone "
            "and the desktop display update. The TV stays quiet, and still shows twenty-nine."
        ) as tr:
            unsub = mk_text("unsubscribe()", 22, C_RED, mono=True).move_to(RIGHT * 0.4 + DOWN * 2.0)
            self.run(tr, FadeIn(unsub), FadeOut(sub_arrows[2]), d_tv[0].animate.set_stroke(C_GRAY).set_fill(C_GRAY, 0.1), t=1.2)
            self.run(tr, Transform(station[2], mk_text("33 C", 26, C_YELLOW).move_to(station[2])), t=0.7)
            self.fan(tr, station, [d_phone, d_desk], C_PURPLE, t=1.0, label="update(33)")
            self.run(
                tr,
                Transform(d_phone[2], mk_text("33 C", 26, C_GREEN).move_to(d_phone[2])),
                Transform(d_desk[2], mk_text("33 C", 26, C_GREEN).move_to(d_desk[2])),
                t=0.8,
            )
        with self.say(
            "The whole idea fits in three words: subscribe, notify, update."
        ) as tr:
            self.run(tr, FadeIn(caption, shift=UP * 0.2), t=1.0)
        self.clear()

        # ---- python -------------------------------------------------------
        head = self.heading("Observer in Python", C_PURPLE)
        code = make_code(cs.OBS_PY_STATION, "python", max_w=7.6, max_h=5.1).move_to(LEFT * 3.0 + DOWN * 0.3)
        st = mk_box("WeatherStation", C_PURPLE, w=2.9, h=0.8, fs=20, mono=True).move_to(RIGHT * 4.3 + UP * 1.6)
        ph = mk_box("PhoneDisplay", C_BLUE, w=2.4, h=0.8, fs=18, mono=True).move_to(RIGHT * 2.9 + DOWN * 1.2)
        tvb = mk_box("TVDisplay", C_BLUE, w=2.4, h=0.8, fs=18, mono=True).move_to(RIGHT * 5.7 + DOWN * 1.2)
        for_arrows = [link(st, ph, C_PURPLE, sw=3), link(st, tvb, C_PURPLE, sw=3)]

        with self.say(
            "Here is the pattern in Python. The station keeps a private list of observers, which "
            "starts out empty."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.5)
            tag = self.show_code(tr, code, "Python", t=0.9)
            cur = self.move_hl(tr, code, None, 1, 2, t=0.6)
        with self.say(
            "The subscribe method adds an observer to that list. The unsubscribe method removes one."
        ) as tr:
            cur = self.move_hl(tr, code, cur, 4, 5, t=0.6)
            self.run(tr, Wait(0.8), t=0.8)
            cur = self.move_hl(tr, code, cur, 7, 8, t=0.6)
        with self.say(
            "The set temperature method changes the station's state. Then it loops over every "
            "registered observer and calls update on each one. The station never checks what kind "
            "of display it is talking to."
        ) as tr:
            cur = self.move_hl(tr, code, cur, 10, 13, t=0.6)
            self.run(tr, FadeIn(st), FadeIn(ph), FadeIn(tvb), *[GrowArrow(a) for a in for_arrows], t=1.2)
            self.fan(tr, st, [ph, tvb], C_PURPLE, t=1.0, label="update(29)")
        self.clear()

        head = self.heading("Observer in Python", C_PURPLE)
        disp = make_code(cs.OBS_PY_DISPLAYS, "python", max_w=8.5, max_h=4.2).move_to(DOWN * 0.3)
        with self.say(
            "Each display is a tiny class with an update method. As long as it has update, the "
            "station can notify it."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, disp, "Python", t=0.9)
            cur = self.move_hl(tr, disp, None, 1, 2, t=0.6)
            self.run(tr, Wait(1.0), t=1.0)
            cur = self.move_hl(tr, disp, cur, 6, 7, t=0.6)
        self.clear(0.4)

        head = self.heading("Observer in Python", C_PURPLE)
        usage = make_code(cs.OBS_PY_USAGE, "python", max_w=6.8, max_h=4.4).move_to(LEFT * 3.4 + DOWN * 0.2)
        out = out_panel(cs.OBS_PY_OUTPUT).move_to(RIGHT * 4.0 + DOWN * 0.2)
        out_lines = list(out[2])
        with self.say(
            "Now we put it together. Create a station and two displays, subscribe both, and set the "
            "temperature to twenty-nine."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, usage, "Python", t=0.9)
            cur = self.move_hl(tr, usage, None, 0, 2, t=0.6)
            cur = self.move_hl(tr, usage, cur, 4, 5, t=0.8)
            cur = self.move_hl(tr, usage, cur, 7, 7, t=0.8)
        with self.say(
            "The output shows one change, and two notifications: the phone and the TV both show "
            "twenty-nine degrees."
        ) as tr:
            self.run(tr, FadeIn(out[0]), FadeIn(out[1]), t=0.6)
            for ln in out_lines:
                self.run(tr, FadeIn(ln, shift=RIGHT * 0.2), t=0.9)
        self.clear()

        # ---- java ---------------------------------------------------------
        head = self.heading("Observer in Java: the interface", C_PURPLE)
        i_obs = mk_box("<<interface>>  Observer", C_PURPLE, w=4.6, h=1.0, fs=24, mono=True).move_to(RIGHT * 1.5 + UP * 1.7)
        i_ph = mk_box("PhoneDisplay", C_BLUE, w=3.2, h=0.9, fs=22, mono=True).move_to(RIGHT * 0.1 + DOWN * 0.8)
        i_tv = mk_box("TVDisplay", C_BLUE, w=3.2, h=0.9, fs=22, mono=True).move_to(RIGHT * 4.0 + DOWN * 0.8)
        i_st = mk_box("WeatherStation", C_PURPLE, w=3.4, h=1.0, fs=22, mono=True).move_to(LEFT * 4.3 + UP * 1.7)
        a_impl1 = link(i_ph, i_obs, C_BLUE, sw=3)
        a_impl2 = link(i_tv, i_obs, C_BLUE, sw=3)
        a_use = link(i_st, i_obs, C_PURPLE, sw=4)
        lbl_use = mk_text("knows only this", 20, C_PURPLE).next_to(a_use, UP, buff=0.12)
        lbl_impl = mk_text("implements", 20, C_BLUE).move_to(RIGHT * 2.0 + UP * 0.45)
        note = mk_text("Any new display just implements Observer.", 28, C_GREEN).move_to(DOWN * 2.6)

        with self.say(
            "In Java, we make the contract explicit with an interface. Observer has a single method "
            "called update. Phone display and TV display both implement it."
        ) as tr:
            self.run(tr, FadeIn(head), FadeIn(i_obs), t=0.8)
            self.run(tr, FadeIn(i_ph), FadeIn(i_tv), GrowArrow(a_impl1), GrowArrow(a_impl2), FadeIn(lbl_impl), t=1.5)
        with self.say(
            "The weather station only knows about the Observer interface. So it can notify any "
            "display without knowing which concrete type it is."
        ) as tr:
            self.run(tr, FadeIn(i_st), GrowArrow(a_use), FadeIn(lbl_use), t=1.3)
            self.fan(tr, i_st, [i_obs], C_PURPLE, t=0.9)
            self.run(tr, FadeIn(note, shift=UP * 0.2), t=0.9)
        self.clear()

        head = self.heading("Observer in Java", C_PURPLE)
        j0 = make_code(cs.OBS_JAVA_IFACE, "java", max_w=9.0, max_h=4.0).move_to(DOWN * 0.3)
        with self.say(
            "Here is the interface. It declares one method, update, that takes the new temperature."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, j0, "Java", t=0.9)
            cur = self.move_hl(tr, j0, None, 3, 5, t=0.8)
        self.clear(0.4)

        head = self.heading("Observer in Java", C_PURPLE)
        j1 = make_code(cs.OBS_JAVA_DISPLAYS, "java", max_w=10.0, max_h=5.0).move_to(DOWN * 0.3)
        with self.say(
            "And here are the two displays that implement it. Each one prints what it received."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, j1, "Java", t=0.9)
            cur = self.move_hl(tr, j1, None, 0, 4, t=0.6)
            self.run(tr, Wait(1.0), t=1.0)
            cur = self.move_hl(tr, j1, cur, 6, 10, t=0.6)
        self.clear(0.4)

        head = self.heading("Observer in Java", C_PURPLE)
        ja = make_code(cs.OBS_JAVA_STATION_A, "java", max_w=11.0, max_h=5.0).move_to(DOWN * 0.3)
        with self.say(
            "The weather station holds a list of observers. Subscribe adds to the list, and "
            "unsubscribe removes from it."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, ja, "Java", t=0.9)
            cur = self.move_hl(tr, ja, None, 1, 1, t=0.6)
            cur = self.move_hl(tr, ja, cur, 4, 6, t=0.8)
            cur = self.move_hl(tr, ja, cur, 8, 10, t=0.8)
        self.clear(0.4)

        head = self.heading("Observer in Java", C_PURPLE)
        jb = make_code(cs.OBS_JAVA_STATION_B, "java", max_w=11.0, max_h=5.0).move_to(DOWN * 0.3)
        with self.say(
            "And set temperature stores the new value, prints it, and calls update on every observer "
            "in the list."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, jb, "Java", t=0.9)
            cur = self.move_hl(tr, jb, None, 2, 3, t=0.6)
            cur = self.move_hl(tr, jb, cur, 5, 7, t=1.0)
        self.clear(0.4)

        head = self.heading("Observer in Java: usage", C_PURPLE)
        ju = make_code(cs.OBS_JAVA_USAGE, "java", max_w=6.8, max_h=4.2).move_to(LEFT * 3.4 + DOWN * 0.2)
        out = out_panel(cs.OBS_PY_OUTPUT).move_to(RIGHT * 4.0 + DOWN * 0.2)
        with self.say(
            "Usage looks the same as in Python. Subscribe a phone display and a TV display, then set "
            "the temperature. The output is identical."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, ju, "Java", t=0.9)
            cur = self.move_hl(tr, ju, None, 2, 3, t=0.8)
            cur = self.move_hl(tr, ju, cur, 5, 5, t=0.8)
            self.run(tr, FadeIn(out), t=1.0)
        self.clear()

        # ---- where useful -------------------------------------------------
        head = self.heading("Where Observer is useful", C_PURPLE)
        chips = chip_row(
            ["GUI event listeners", "Notification systems", "Live dashboards",
             "Event-driven apps", "Model-view updates"],
            C_PURPLE, fs=24, w=3.8, h=0.95,
        ).move_to(UP * 0.9)
        cautions = VGroup(
            mk_text("Watch out for:", 26, C_RED),
            mk_text("- Forgotten subscriptions can cause memory leaks.", 24),
            mk_text("- Observers that trigger more changes can create notification loops.", 24),
            mk_text("- Real systems often use async messages or event queues.", 24),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        cbox = SurroundingRectangle(cautions, color=C_RED, buff=0.25, corner_radius=0.12, stroke_width=2)
        cg = VGroup(cbox, cautions).move_to(DOWN * 2.35)
        with self.say(
            "You will meet Observer in graphical interfaces as event listeners, in notification "
            "systems, in live dashboards, in event-driven applications, and in model-view designs."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            self.run(tr, LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in chips], lag_ratio=0.5), t=4.5)
        with self.say(
            "A few cautions. Subscriptions must be managed, or forgotten observers can leak memory. "
            "Observers that cause further changes can create unexpected notification loops. And in "
            "real systems, direct method calls are often replaced by asynchronous messaging or event "
            "queues, but the idea stays the same."
        ) as tr:
            self.run(tr, FadeIn(cg, shift=UP * 0.2), t=1.5)
            self.run(tr, Indicate(cautions[1], color=C_YELLOW), t=1.0)
            self.run(tr, Indicate(cautions[2], color=C_YELLOW), t=1.0)
            self.run(tr, Indicate(cautions[3], color=C_YELLOW), t=1.0)
        self.clear()

    # =====================================================================
    # STRATEGY
    # =====================================================================
    def strategy(self):
        self.section_card(
            "Pattern 2", "Strategy", C_ORANGE, "Choose how to do it",
            "Pattern two: Strategy.",
        )

        # ---- analogy ------------------------------------------------------
        head = self.heading("Analogy: choosing a route", C_ORANGE)
        a_pt = Dot(LEFT * 5.0 + UP * 0.2, radius=0.2, color=C_BLUE)
        b_pt = Dot(RIGHT * 5.0 + UP * 0.2, radius=0.2, color=C_GREEN)
        a_lbl = mk_text("Start", 22).next_to(a_pt, DOWN, buff=0.25)
        b_lbl = mk_text("Airport", 22).next_to(b_pt, DOWN, buff=0.25)
        r_fast = ArcBetweenPoints(a_pt.get_center(), b_pt.get_center(), angle=-TAU / 5, color=C_ORANGE, stroke_width=7)
        r_short = Line(a_pt.get_center(), b_pt.get_center(), color=C_ORANGE, stroke_width=7)
        r_toll = ArcBetweenPoints(a_pt.get_center(), b_pt.get_center(), angle=TAU / 5, color=C_ORANGE, stroke_width=7)
        btns = VGroup(
            mk_box("Fastest", C_ORANGE, w=2.6, h=0.8, fs=24),
            mk_box("Shortest", C_ORANGE, w=2.6, h=0.8, fs=24),
            mk_box("Avoid tolls", C_ORANGE, w=2.6, h=0.8, fs=24),
        ).arrange(RIGHT, buff=0.4).move_to(DOWN * 2.2)

        with self.say(
            "Imagine a navigation app. Sometimes you want the fastest route. Sometimes the shortest "
            "route. Sometimes a route that avoids toll roads."
        ) as tr:
            self.run(tr, FadeIn(head), FadeIn(a_pt), FadeIn(b_pt), FadeIn(a_lbl), FadeIn(b_lbl), FadeIn(btns), t=1.0)
            self.run(tr, Create(r_fast), btns[0][0].animate.set_fill(C_ORANGE, 0.7), t=1.0)
            self.run(tr, ReplacementTransform(r_fast, r_short), btns[0][0].animate.set_fill(C_ORANGE, 0.22), btns[1][0].animate.set_fill(C_ORANGE, 0.7), t=1.0)
            self.run(tr, ReplacementTransform(r_short, r_toll), btns[1][0].animate.set_fill(C_ORANGE, 0.22), btns[2][0].animate.set_fill(C_ORANGE, 0.7), t=1.0)
        with self.say(
            "The destination stays the same, but the strategy for reaching it changes."
        ) as tr:
            self.run(tr, Indicate(b_pt, color=C_YELLOW, scale_factor=1.8), t=1.5)

        core = VGroup(
            mk_text("Interchangeable algorithms behind a common interface,", 28),
            mk_text("so the client can switch between them.", 28),
        ).arrange(DOWN, buff=0.12)
        core_box = SurroundingRectangle(core, color=C_ORANGE, buff=0.28, corner_radius=0.15, stroke_width=3)
        core_g = VGroup(core_box, core).move_to(UP * 2.55)
        with self.say(
            "That is the Strategy pattern. It encapsulates interchangeable algorithms behind a "
            "common interface, so the client can switch between them."
        ) as tr:
            self.run(tr, FadeIn(core_g, shift=DOWN * 0.2), t=1.3)
        self.clear()

        # ---- problem ------------------------------------------------------
        head = self.heading("The problem: one big method", C_RED)
        big = RoundedRectangle(corner_radius=0.15, width=9.0, height=2.8, color=C_RED, fill_color=C_RED, fill_opacity=0.12, stroke_width=3).move_to(DOWN * 0.1)
        big_lbl = mk_text("NavigationApp.navigate()", 24, C_WHITE, mono=True).move_to(big.get_top() + DOWN * 0.35)
        lines = [
            "if fastest: calculate fastest route",
            "elif shortest: calculate shortest route",
            "elif avoid_tolls: calculate toll-free route",
        ]
        line_mobs = VGroup(*[mk_text(s, 22, C_WHITE, mono=True) for s in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        line_mobs.next_to(big_lbl, DOWN, buff=0.3).align_to(big, LEFT).shift(RIGHT * 0.4)
        more = [
            mk_text("elif scenic: ...", 22, C_RED, mono=True),
            mk_text("elif no_highways: ...", 22, C_RED, mono=True),
            mk_text("elif walking: ...", 22, C_RED, mono=True),
        ]
        warn = mk_text("Too many conditions.", 34, C_RED).move_to(DOWN * 3.2)

        with self.say(
            "Here is the problem. Suppose the navigation app handles every route type inside one "
            "large method, with a branch for each one."
        ) as tr:
            self.run(tr, FadeIn(head), FadeIn(big), FadeIn(big_lbl), t=0.9)
            self.run(tr, LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in line_mobs], lag_ratio=0.5), t=2.5)
        with self.say(
            "Then someone asks for a scenic route. Then a route without highways. Then a walking "
            "mode. The method keeps growing, every change risks breaking an older branch, and it "
            "becomes hard to read and hard to test."
        ) as tr:
            base_y = line_mobs[-1].get_y() + 0.9
            for i, m in enumerate(more):
                m.move_to([0, base_y - 0.46 * (i + 1), 0]).align_to(line_mobs, LEFT)
            new_big = RoundedRectangle(corner_radius=0.15, width=9.0, height=4.6, color=C_RED, fill_color=C_RED, fill_opacity=0.18, stroke_width=3).move_to(DOWN * 0.1)
            new_lbl = mk_text("NavigationApp.navigate()", 24, C_WHITE, mono=True).move_to(new_big.get_top() + DOWN * 0.35)
            self.run(
                tr,
                Transform(big, new_big), Transform(big_lbl, new_lbl),
                line_mobs.animate.shift(UP * 0.9),
                t=0.9,
            )
            for m in more:
                self.run(tr, FadeIn(m, shift=RIGHT * 0.2), t=0.8)
            self.run(tr, FadeIn(warn, shift=UP * 0.2), t=0.8)
        self.clear()

        # ---- strategy introduced -----------------------------------------
        head = self.heading("Strategy: swap behavior", C_ORANGE)
        app = mk_box("NavigationApp", C_BLUE, w=3.6, h=1.1, fs=26, mono=True).move_to(LEFT * 4.0 + UP * 0.6)
        dest = mk_text("Destination: Airport", 24, C_GREEN).next_to(app, UP, buff=0.35)
        s_fast = mk_box("FastestRoute", C_ORANGE, w=3.4, h=0.9, fs=24, mono=True).move_to(RIGHT * 3.6 + UP * 1.9)
        s_short = mk_box("ShortestRoute", C_ORANGE, w=3.4, h=0.9, fs=24, mono=True).move_to(RIGHT * 3.6 + UP * 0.6)
        s_toll = mk_box("TollFreeRoute", C_ORANGE, w=3.4, h=0.9, fs=24, mono=True).move_to(RIGHT * 3.6 + DOWN * 0.7)
        strat = [s_fast, s_short, s_toll]
        conns = [link(app, s, C_GRAY, sw=3) for s in strat]
        res_box = RoundedRectangle(corner_radius=0.12, width=6.6, height=0.9, color=C_GREEN, fill_color="#06210F", fill_opacity=0.9, stroke_width=3).move_to(DOWN * 2.3 + LEFT * 0.8)
        res_text = mk_text("Fastest route to Airport", 28, C_GREEN, mono=True).move_to(res_box)
        cap = mk_text("Swap behavior without rewriting the client.", 32, C_WHITE).move_to(DOWN * 3.4)

        with self.say(
            "Strategy gives each algorithm its own class. Here we have three strategies: fastest, "
            "shortest, and toll free. The navigation app is connected to them through one shared "
            "interface."
        ) as tr:
            self.run(tr, FadeIn(head), FadeIn(app), FadeIn(dest), t=0.9)
            self.run(tr, LaggedStart(*[FadeIn(s, shift=LEFT * 0.3) for s in strat], lag_ratio=0.3), t=1.4)
            self.run(tr, *[GrowArrow(c) for c in conns], t=1.0)
        with self.say(
            "The destination is the airport. First, the app selects the fastest route strategy, and "
            "asks it to calculate."
        ) as tr:
            self.run(
                tr,
                conns[0].animate.set_color(C_ORANGE).set_stroke(width=7),
                s_fast[0].animate.set_fill(C_ORANGE, 0.7),
                t=0.9,
            )
            self.fan(tr, app, [s_fast], C_ORANGE, t=0.8, label="calculate()")
            self.run(tr, FadeIn(res_box), FadeIn(res_text), t=0.8)
        with self.say(
            "Now the app switches to the toll free strategy. The destination is the same, and the "
            "app itself is untouched. Only the strategy it holds has changed, so the result changes."
        ) as tr:
            self.run(
                tr,
                conns[0].animate.set_color(C_GRAY).set_stroke(width=3),
                s_fast[0].animate.set_fill(C_ORANGE, 0.22),
                conns[2].animate.set_color(C_ORANGE).set_stroke(width=7),
                s_toll[0].animate.set_fill(C_ORANGE, 0.7),
                t=1.0,
            )
            self.fan(tr, app, [s_toll], C_ORANGE, t=0.8, label="calculate()")
            self.run(tr, Transform(res_text, mk_text("Toll-free route to Airport", 28, C_GREEN, mono=True).move_to(res_box)), t=0.8)
            self.run(tr, FadeIn(cap, shift=UP * 0.2), t=1.0)
        self.clear()

        # ---- python -------------------------------------------------------
        head = self.heading("Strategy in Python", C_ORANGE)
        c1 = make_code(cs.STR_PY_STRATEGIES, "python", max_w=9.5, max_h=4.4).move_to(DOWN * 0.3)
        with self.say(
            "In Python, each strategy is a small class with the same method name: calculate. They "
            "take a destination and return a description of the route."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, c1, "Python", t=0.9)
            cur = self.move_hl(tr, c1, None, 1, 2, t=0.6)
            self.run(tr, Wait(1.0), t=1.0)
            cur = self.move_hl(tr, c1, cur, 6, 7, t=0.6)
        self.clear(0.4)

        head = self.heading("Strategy in Python", C_ORANGE)
        c2 = make_code(cs.STR_PY_APP, "python", max_w=7.2, max_h=5.0).move_to(LEFT * 3.2 + DOWN * 0.3)
        mini_app = mk_box("NavigationApp", C_BLUE, w=3.3, h=0.9, fs=20, mono=True).move_to(RIGHT * 4.0 + UP * 1.2)
        mini_st = mk_box("strategy", C_ORANGE, w=3.3, h=0.9, fs=20, mono=True).move_to(RIGHT * 4.0 + DOWN * 1.3)
        mini_link = link(mini_app, mini_st, C_ORANGE, sw=4)
        with self.say(
            "The navigation app receives a strategy when it is created, and keeps it. The navigate "
            "method does not contain any route logic. It simply delegates to whichever strategy it "
            "currently holds."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, c2, "Python", t=0.9)
            cur = self.move_hl(tr, c2, None, 1, 2, t=0.6)
            cur = self.move_hl(tr, c2, cur, 7, 8, t=1.0)
            self.run(tr, FadeIn(mini_app), FadeIn(mini_st), GrowArrow(mini_link), t=1.0)
            self.fan(tr, mini_app, [mini_st], C_ORANGE, t=0.8, label="calculate()")
        with self.say(
            "The set strategy method lets us change the behavior at runtime. The app never needs to "
            "know the internal details of any algorithm."
        ) as tr:
            cur = self.move_hl(tr, c2, cur, 4, 5, t=0.6)
            self.run(tr, Indicate(mini_st, color=C_YELLOW), t=1.2)
        self.clear()

        head = self.heading("Strategy in Python", C_ORANGE)
        su = make_code(cs.STR_PY_USAGE, "python", max_w=6.6, max_h=3.8).move_to(LEFT * 3.4 + DOWN * 0.2)
        out = out_panel(cs.STR_PY_OUTPUT, color=C_GREEN).move_to(RIGHT * 3.8 + DOWN * 0.2)
        out_lines = list(out[2])
        with self.say(
            "In the usage, we start with the fastest strategy and navigate to the airport. Then we "
            "switch to the shortest strategy, and navigate again."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, su, "Python", t=0.9)
            cur = self.move_hl(tr, su, None, 0, 1, t=0.7)
            self.run(tr, FadeIn(out[0]), FadeIn(out[1]), FadeIn(out_lines[0], shift=RIGHT * 0.2), t=0.9)
            cur = self.move_hl(tr, su, cur, 3, 4, t=0.7)
            self.run(tr, FadeIn(out_lines[1], shift=RIGHT * 0.2), t=0.9)
        note = mk_text("This shows the design structure. It does not calculate real road routes.", 24, C_GRAY).move_to(DOWN * 3.2)
        with self.say(
            "One honest note. This example illustrates the design structure. It does not calculate "
            "actual road routes."
        ) as tr:
            self.run(tr, FadeIn(note, shift=UP * 0.2), t=1.2)
        self.clear()

        # ---- java ---------------------------------------------------------
        head = self.heading("Strategy in Java", C_ORANGE)
        j1 = make_code(cs.STR_JAVA_STRATEGIES, "java", max_w=11.0, max_h=5.0).move_to(DOWN * 0.3)
        with self.say(
            "In Java, the shared interface is explicit. Route strategy declares a calculate method. "
            "Fastest route and shortest route both implement it."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, j1, "Java", t=0.9)
            cur = self.move_hl(tr, j1, None, 0, 2, t=0.6)
            self.run(tr, Wait(1.0), t=1.0)
            cur = self.move_hl(tr, j1, cur, 4, 8, t=0.6)
        self.clear(0.4)

        head = self.heading("Strategy in Java", C_ORANGE)
        j2 = make_code(cs.STR_JAVA_APP, "java", max_w=10.0, max_h=5.0).move_to(DOWN * 0.3)
        with self.say(
            "The navigation app stores a route strategy, not a specific class. Because the field is "
            "typed as the interface, any implementation can be plugged in, now or later."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, j2, "Java", t=0.9)
            cur = self.move_hl(tr, j2, None, 1, 1, t=0.6)
            cur = self.move_hl(tr, j2, cur, 3, 5, t=0.9)
            cur = self.move_hl(tr, j2, cur, 7, 9, t=0.9)
            cur = self.move_hl(tr, j2, cur, 11, 13, t=0.9)
        self.clear(0.4)

        head = self.heading("Strategy in Java: usage", C_ORANGE)
        ju = make_code(cs.STR_JAVA_USAGE, "java", max_w=9.0, max_h=3.0).move_to(UP * 1.2)
        app = mk_box("app", C_BLUE, w=2.0, h=0.8, fs=22, mono=True).move_to(LEFT * 3.5 + DOWN * 2.5)
        sf = mk_box("FastestRoute", C_ORANGE, w=3.2, h=0.7, fs=20, mono=True).move_to(RIGHT * 2.5 + DOWN * 1.8)
        ss = mk_box("ShortestRoute", C_ORANGE, w=3.2, h=0.7, fs=20, mono=True).move_to(RIGHT * 2.5 + DOWN * 3.0)
        l1 = link(app, sf, C_ORANGE, sw=5)
        l2 = link(app, ss, C_GRAY, sw=3)
        with self.say(
            "Usage looks the same. Create the app with the fastest strategy and navigate. Then call "
            "set strategy with a shortest route, and navigate again."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, ju, "Java", t=0.9)
            self.run(tr, FadeIn(app), FadeIn(sf), FadeIn(ss), GrowArrow(l1), GrowArrow(l2), t=1.0)
            cur = self.move_hl(tr, ju, None, 0, 1, t=0.6)
            self.fan(tr, app, [sf], C_ORANGE, t=0.7, label="calculate()")
            cur = self.move_hl(tr, ju, cur, 3, 4, t=0.6)
            self.run(
                tr,
                Transform(l1, link(app, sf, C_GRAY, sw=3)),
                Transform(l2, link(app, ss, C_ORANGE, sw=5)),
                sf[0].animate.set_fill(C_ORANGE, 0.1),
                ss[0].animate.set_fill(C_ORANGE, 0.6),
                t=0.9,
            )
            self.fan(tr, app, [ss], C_ORANGE, t=0.7, label="calculate()")
        self.clear()

        # ---- versus conditional ------------------------------------------
        head = self.heading("Strategy versus a large conditional", C_ORANGE)
        left_code = make_code(cs.STR_WITHOUT, "python", max_w=5.9, max_h=3.9).move_to(LEFT * 3.5 + DOWN * 0.3)
        right_code = make_code(cs.STR_WITH, "python", max_w=5.9, max_h=3.9).move_to(RIGHT * 3.5 + DOWN * 0.3).align_to(left_code, UP)
        lp = SurroundingRectangle(left_code, color=C_RED, buff=0.2, corner_radius=0.1, stroke_width=3)
        rp = SurroundingRectangle(right_code, color=C_GREEN, buff=0.2, corner_radius=0.1, stroke_width=3)
        l_lbl = mk_text("Without Strategy", 26, C_RED).next_to(lp, UP, buff=0.15)
        r_lbl = mk_text("With Strategy", 26, C_GREEN).next_to(rp, UP, buff=0.15)
        l_note = mk_text("Grows with every new algorithm", 22, C_RED).next_to(lp, DOWN, buff=0.2)
        r_note = mk_text("One class per algorithm, shared interface", 22, C_GREEN).next_to(rp, DOWN, buff=0.2)
        with self.say(
            "Here is the comparison. Without Strategy, one method contains every branch, and it "
            "grows each time a new algorithm is added."
        ) as tr:
            self.run(tr, FadeIn(head), FadeIn(l_lbl), FadeIn(lp), FadeIn(left_code), t=1.2)
            self.run(tr, FadeIn(l_note), t=0.8)
        with self.say(
            "With Strategy, each algorithm lives in its own class, and the client talks to a shared "
            "interface."
        ) as tr:
            self.run(tr, FadeIn(r_lbl), FadeIn(rp), FadeIn(right_code), t=1.2)
            self.run(tr, FadeIn(r_note), t=0.8)
        caveat = mk_text("A few simple conditionals are not automatically a problem.", 26, C_YELLOW).move_to(DOWN * 3.5)
        with self.say(
            "That said, a few simple conditionals are not automatically a problem. Strategy pays "
            "off when the algorithms are interchangeable, have genuinely different implementations, "
            "or need to be chosen independently."
        ) as tr:
            self.run(tr, FadeIn(caveat, shift=UP * 0.2), t=1.2)
        self.clear()

        # ---- real world ----------------------------------------------------
        head = self.heading("Where Strategy is useful", C_ORANGE)
        chips = chip_row(
            ["Pricing algorithms", "Payment methods", "Sorting and filtering",
             "Compression algorithms", "Validation rules", "Interchangeable ML models"],
            C_ORANGE, fs=24, w=3.9, h=1.0,
        ).move_to(DOWN * 0.1)
        with self.say(
            "Strategy shows up in pricing algorithms, payment methods, sorting and filtering "
            "approaches, compression algorithms, validation rules, and even machine learning, "
            "where different prediction models can be swapped behind the same interface."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            self.run(tr, LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in chips], lag_ratio=0.6), t=7.0)
        self.clear()

    # =====================================================================
    # COMMAND
    # =====================================================================
    def command(self):
        self.section_card(
            "Pattern 3", "Command", C_ORANGE, "Package what to do",
            "Pattern three: Command.",
        )

        # ---- analogy ------------------------------------------------------
        head = self.heading("Analogy: a remote control", C_ORANGE)
        remote = RoundedRectangle(corner_radius=0.25, width=1.9, height=3.6, color=C_BLUE, fill_color=C_BLUE, fill_opacity=0.18, stroke_width=4).move_to(LEFT * 4.5 + DOWN * 0.1)
        btn_on = Circle(radius=0.28, color=C_GREEN, fill_color=C_GREEN, fill_opacity=0.7).move_to(remote.get_center() + UP * 0.9)
        btn_off = Circle(radius=0.28, color=C_RED, fill_color=C_RED, fill_opacity=0.7).move_to(remote.get_center() + DOWN * 0.1)
        r_lbl = mk_text("Remote", 22).next_to(remote, DOWN, buff=0.2)
        tv = mk_box("Television", C_BLUE, w=3.0, h=1.0, fs=26).move_to(RIGHT * 3.6 + UP * 0.2)
        cmd_chip = mk_box("Command: knows what to do", C_ORANGE, w=4.2, h=0.9, fs=22).move_to(LEFT * 0.2 + UP * 1.6)

        with self.say(
            "Think about a remote control. You press a button, and something happens. The button "
            "does not understand how the television works inside."
        ) as tr:
            self.run(tr, FadeIn(head), FadeIn(remote), FadeIn(btn_on), FadeIn(btn_off), FadeIn(r_lbl), FadeIn(tv), t=1.2)
            self.run(tr, Indicate(btn_on, color=C_YELLOW, scale_factor=1.5), t=1.0)
            self.fan(tr, remote, [tv], C_ORANGE, t=1.0)
            self.run(tr, tv[0].animate.set_fill(C_GREEN, 0.5).set_stroke(C_GREEN), t=0.6)
        with self.say(
            "The button simply triggers a command, and the command knows exactly what action to "
            "perform."
        ) as tr:
            self.run(tr, FadeIn(cmd_chip, shift=DOWN * 0.2), t=1.2)
            self.run(tr, Indicate(cmd_chip, color=C_YELLOW), t=1.2)

        core = VGroup(
            mk_text("A request becomes an object, separating who asks", 28),
            mk_text("for an action from who performs it.", 28),
        ).arrange(DOWN, buff=0.12)
        core_box = SurroundingRectangle(core, color=C_ORANGE, buff=0.28, corner_radius=0.15, stroke_width=3)
        core_g = VGroup(core_box, core).move_to(DOWN * 2.8)
        with self.say(
            "That is the Command pattern. It encapsulates a request as an object, separating the "
            "object that asks for an action from the object that performs it."
        ) as tr:
            self.run(tr, FadeIn(core_g, shift=UP * 0.2), t=1.3)
        self.clear()

        # ---- problem ------------------------------------------------------
        head = self.heading("The problem: the remote knows too much", C_RED)
        rem = mk_box("RemoteControl", C_BLUE, w=3.3, h=1.0, fs=26, mono=True).move_to(LEFT * 4.3 + UP * 0.9)
        d_light = mk_box("Light", C_BLUE, w=2.8, h=0.85, fs=24).move_to(RIGHT * 3.7 + UP * 2.1)
        d_fan = mk_box("Fan", C_BLUE, w=2.8, h=0.85, fs=24).move_to(RIGHT * 3.7 + UP * 0.8)
        d_tv = mk_box("Television", C_BLUE, w=2.8, h=0.85, fs=24).move_to(RIGHT * 3.7 + DOWN * 0.5)
        d_new = mk_box("Speaker", C_BLUE, w=2.8, h=0.85, fs=24).move_to(RIGHT * 3.7 + DOWN * 1.8)
        devs = [d_light, d_fan, d_tv]
        arrs = [link(rem, d, C_RED, sw=3) for d in devs]
        arr_new = link(rem, d_new, C_RED, sw=3)
        special = VGroup(*[
            mk_text(s, 19, C_WHITE, mono=True)
            for s in ("if button 1: light.turn_on()", "if button 2: fan.start()", "if button 3: tv.power()")
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.14).next_to(rem, DOWN, buff=0.4).align_to(rem, LEFT).shift(LEFT * 0.2)
        sp_box = SurroundingRectangle(special, color=C_GRAY, buff=0.18, corner_radius=0.1, stroke_width=2)
        sp_new = mk_text("if button 4: speaker.play()", 19, C_RED, mono=True)
        warn = mk_text("The remote knows too much.", 34, C_RED).move_to(DOWN * 3.3)

        with self.say(
            "Now imagine a remote control wired directly to a light, a fan, and a television."
        ) as tr:
            self.run(tr, FadeIn(head), FadeIn(rem), t=0.8)
            self.run(tr, LaggedStart(*[FadeIn(d, shift=LEFT * 0.3) for d in devs], lag_ratio=0.3), t=1.2)
            self.run(tr, *[GrowArrow(a) for a in arrs], t=0.9)
        with self.say(
            "The remote now contains special-case logic for every device: which button turns on "
            "which light, which button starts which fan."
        ) as tr:
            self.run(tr, FadeIn(sp_box), FadeIn(special), t=1.5)
            self.fan(tr, rem, devs, C_RED, t=1.0)
        sp_new.next_to(special, DOWN, buff=0.14).align_to(special, LEFT)
        sp_box_new = SurroundingRectangle(VGroup(special, sp_new), color=C_RED, buff=0.18, corner_radius=0.1, stroke_width=2)
        with self.say(
            "Add a speaker, and the remote must be rewritten again. The more devices we add, the "
            "more complicated the remote becomes. The remote knows too much."
        ) as tr:
            self.run(tr, FadeIn(d_new, shift=LEFT * 0.3), GrowArrow(arr_new), t=1.0)
            self.run(tr, FadeIn(sp_new), Transform(sp_box, sp_box_new), t=0.9)
            self.run(tr, FadeIn(warn, shift=UP * 0.2), t=0.9)
            self.run(tr, Indicate(rem, color=C_RED), t=0.9)
        self.clear()

        # ---- command introduced ------------------------------------------
        head = self.heading("Command: remote -> command -> device", C_ORANGE)
        rem = mk_box("RemoteControl", C_BLUE, w=3.2, h=1.1, fs=24, mono=True).move_to(LEFT * 4.6 + UP * 0.6)
        c_on = mk_box("LightOnCommand", C_ORANGE, w=3.4, h=0.9, fs=22, mono=True).move_to(UP * 1.5)
        c_off = mk_box("LightOffCommand", C_ORANGE, w=3.4, h=0.9, fs=22, mono=True).move_to(DOWN * 0.1)
        light = VGroup(
            Circle(radius=0.7, color=C_GRAY, fill_color=C_GRAY, fill_opacity=0.35, stroke_width=5),
            mk_text("Light", 22),
        ).move_to(RIGHT * 4.6 + UP * 0.6)
        state = mk_text("OFF", 28, C_GRAY).next_to(light, DOWN, buff=0.25)
        chain = mk_text("RemoteControl -> Command -> Light", 30, C_WHITE).move_to(DOWN * 3.2)
        l_rem_on = link(rem, c_on, C_ORANGE, sw=4)
        l_on_light = link(c_on, light, C_ORANGE, sw=4)
        l_rem_off = link(rem, c_off, C_GRAY, sw=3)
        l_off_light = link(c_off, light, C_GRAY, sw=3)

        with self.say(
            "The Command pattern puts a command object between the remote and the device. Meet the "
            "light on command and the light off command. Each one stores a reference to the light."
        ) as tr:
            self.run(tr, FadeIn(head), FadeIn(rem), FadeIn(light), FadeIn(state), t=0.9)
            self.run(tr, FadeIn(c_on, shift=DOWN * 0.2), FadeIn(c_off, shift=UP * 0.2), t=1.2)
            self.run(tr, GrowArrow(l_on_light), GrowArrow(l_off_light), t=1.0)
        with self.say(
            "When the user presses a button, the remote hands the request to its current command. "
            "The command then calls the light, and the light turns on."
        ) as tr:
            self.run(tr, GrowArrow(l_rem_on), c_on[0].animate.set_fill(C_ORANGE, 0.7), t=0.9)
            self.fan(tr, rem, [c_on], C_ORANGE, t=0.8, label="execute()")
            self.fan(tr, c_on, [light], C_GREEN, t=0.8, label="turn_on()")
            self.run(
                tr,
                light[0].animate.set_fill(C_YELLOW, 0.85).set_stroke(C_YELLOW),
                Transform(state, mk_text("ON", 28, C_YELLOW).move_to(state)),
                t=0.8,
            )
        with self.say(
            "Now give the same remote a different command. Press the button again, and the light "
            "turns off. The remote never needed to know anything about lights. It only knows how "
            "to execute a command."
        ) as tr:
            self.run(
                tr,
                Transform(l_rem_on, link(rem, c_on, C_GRAY, sw=3)),
                c_on[0].animate.set_fill(C_ORANGE, 0.22),
                Transform(l_rem_off, link(rem, c_off, C_ORANGE, sw=4)),
                c_off[0].animate.set_fill(C_ORANGE, 0.7),
                t=1.0,
            )
            self.fan(tr, rem, [c_off], C_ORANGE, t=0.8, label="execute()")
            self.fan(tr, c_off, [light], C_GREEN, t=0.8, label="turn_off()")
            self.run(
                tr,
                light[0].animate.set_fill(C_GRAY, 0.35).set_stroke(C_GRAY),
                Transform(state, mk_text("OFF", 28, C_GRAY).move_to(state)),
                t=0.8,
            )
            self.run(tr, FadeIn(chain, shift=UP * 0.2), t=1.0)
        self.clear()

        # ---- python -------------------------------------------------------
        head = self.heading("Command in Python", C_ORANGE)
        p1 = make_code(cs.CMD_PY_LIGHT, "python", max_w=8.0, max_h=4.0).move_to(DOWN * 0.3)
        with self.say(
            "In Python, we start with the receiver, the object that does the real work. The light "
            "can turn on and turn off."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, p1, "Python", t=0.9)
            cur = self.move_hl(tr, p1, None, 1, 2, t=0.6)
            cur = self.move_hl(tr, p1, cur, 4, 5, t=1.0)
        self.clear(0.4)

        head = self.heading("Command in Python", C_ORANGE)
        p2 = make_code(cs.CMD_PY_COMMANDS, "python", max_w=9.0, max_h=5.0).move_to(DOWN * 0.3)
        with self.say(
            "Each command stores a reference to the light, and has an execute method. The light on "
            "command calls turn on. The light off command calls turn off."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, p2, "Python", t=0.9)
            cur = self.move_hl(tr, p2, None, 1, 2, t=0.6)
            cur = self.move_hl(tr, p2, cur, 4, 5, t=1.0)
            cur = self.move_hl(tr, p2, cur, 9, 10, t=0.8)
            cur = self.move_hl(tr, p2, cur, 12, 13, t=0.8)
        self.clear(0.4)

        head = self.heading("Command in Python", C_ORANGE)
        p3 = make_code(cs.CMD_PY_REMOTE, "python", max_w=7.2, max_h=5.0).move_to(LEFT * 3.2 + DOWN * 0.3)
        m_rem = mk_box("RemoteControl", C_BLUE, w=3.2, h=0.8, fs=19, mono=True).move_to(RIGHT * 4.0 + UP * 1.6)
        m_cmd = mk_box("command", C_ORANGE, w=3.2, h=0.8, fs=19, mono=True).move_to(RIGHT * 4.0 + DOWN * 0.1)
        m_light = mk_box("Light", C_BLUE, w=3.2, h=0.8, fs=19, mono=True).move_to(RIGHT * 4.0 + DOWN * 1.8)
        ma1 = link(m_rem, m_cmd, C_ORANGE, sw=3)
        ma2 = link(m_cmd, m_light, C_ORANGE, sw=3)
        with self.say(
            "The remote control holds a current command. Set command passes one in. Press button "
            "checks that a command exists, and calls its execute method."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, p3, "Python", t=0.9)
            cur = self.move_hl(tr, p3, None, 1, 2, t=0.6)
            cur = self.move_hl(tr, p3, cur, 4, 5, t=0.9)
            cur = self.move_hl(tr, p3, cur, 7, 9, t=0.9)
        with self.say(
            "Notice that the remote never mentions the light. It invokes the command, and the "
            "command calls the light."
        ) as tr:
            self.run(tr, FadeIn(m_rem), FadeIn(m_cmd), FadeIn(m_light), GrowArrow(ma1), GrowArrow(ma2), t=1.2)
            self.fan(tr, m_rem, [m_cmd], C_ORANGE, t=0.7, label="execute()")
            self.fan(tr, m_cmd, [m_light], C_GREEN, t=0.7, label="turn_on()")
        self.clear()

        head = self.heading("Command in Python", C_ORANGE)
        pu = make_code(cs.CMD_PY_USAGE, "python", max_w=7.0, max_h=4.6).move_to(LEFT * 3.2 + DOWN * 0.2)
        out = out_panel(cs.CMD_PY_OUTPUT).move_to(RIGHT * 4.0 + DOWN * 0.2)
        out_lines = list(out[2])
        with self.say(
            "Here is the usage. We create a light and a remote. We give the remote a light on "
            "command and press the button. Then we give it a light off command and press again."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, pu, "Python", t=0.9)
            cur = self.move_hl(tr, pu, None, 0, 1, t=0.6)
            cur = self.move_hl(tr, pu, cur, 3, 4, t=0.8)
            self.run(tr, FadeIn(out[0]), FadeIn(out[1]), FadeIn(out_lines[0], shift=RIGHT * 0.2), t=0.9)
            cur = self.move_hl(tr, pu, cur, 6, 7, t=0.8)
            self.run(tr, FadeIn(out_lines[1], shift=RIGHT * 0.2), t=0.9)
        self.clear()

        # ---- java ---------------------------------------------------------
        head = self.heading("Command in Java: object diagram", C_ORANGE)
        o_rem = mk_box("RemoteControl", C_BLUE, w=3.0, h=0.9, fs=20, mono=True).move_to(LEFT * 4.9 + UP * 0.2)
        o_if = mk_box("<<interface>> Command", C_ORANGE, w=4.2, h=0.9, fs=19, mono=True).move_to(LEFT * 0.4 + UP * 1.6)
        o_on = mk_box("LightOnCommand", C_ORANGE, w=3.2, h=0.9, fs=19, mono=True).move_to(LEFT * 0.4 + DOWN * 0.4)
        o_light = mk_box("Light", C_BLUE, w=2.4, h=0.9, fs=20, mono=True).move_to(RIGHT * 5.0 + DOWN * 0.4)
        oa1 = link(o_rem, o_if, C_ORANGE, sw=3)
        oa2 = link(o_on, o_if, C_ORANGE, sw=3)
        oa3 = link(o_on, o_light, C_GREEN, sw=3)
        with self.say(
            "In Java, the same structure uses an interface. Command declares one method: execute. "
            "The remote control holds a Command, not a specific one. Light on command implements the "
            "interface, and calls the light."
        ) as tr:
            self.run(tr, FadeIn(head), FadeIn(o_rem), FadeIn(o_if), t=1.0)
            self.run(tr, GrowArrow(oa1), FadeIn(o_on), GrowArrow(oa2), FadeIn(o_light), GrowArrow(oa3), t=1.4)
            self.fan(tr, o_rem, [o_if], C_ORANGE, t=0.6, label="execute()")
            self.fan(tr, o_on, [o_light], C_GREEN, t=0.6, label="turnOn()")
        self.clear(0.4)

        head = self.heading("Command in Java", C_ORANGE)
        j1 = make_code(cs.CMD_JAVA_IFACE, "java", max_w=9.0, max_h=5.0).move_to(DOWN * 0.3)
        with self.say(
            "The interface has just execute. And the light is the receiver, with turn on and turn "
            "off methods that print their state."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, j1, "Java", t=0.9)
            cur = self.move_hl(tr, j1, None, 0, 2, t=0.6)
            cur = self.move_hl(tr, j1, cur, 4, 12, t=1.2)
        self.clear(0.4)

        head = self.heading("Command in Java", C_ORANGE)
        j2 = make_code(cs.CMD_JAVA_ON, "java", max_w=9.0, max_h=5.0).move_to(DOWN * 0.3)
        j2b = make_code(cs.CMD_JAVA_OFF, "java", max_w=9.0, max_h=5.0).move_to(DOWN * 0.3)
        with self.say(
            "Light on command implements Command. It receives a light in its constructor, and "
            "execute calls turn on."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, j2, "Java", t=0.9)
            cur = self.move_hl(tr, j2, None, 1, 5, t=0.8)
            cur = self.move_hl(tr, j2, cur, 7, 9, t=1.0)
        with self.say(
            "Light off command has the same shape, except that execute calls turn off."
        ) as tr:
            self.run(tr, FadeOut(j2), FadeOut(cur), FadeIn(j2b), t=0.8)
            cur = self.move_hl(tr, j2b, None, 7, 9, t=0.8)
        self.clear(0.4)

        head = self.heading("Command in Java", C_ORANGE)
        j3 = make_code(cs.CMD_JAVA_REMOTE, "java", max_w=9.0, max_h=5.0).move_to(DOWN * 0.3)
        with self.say(
            "The remote control stores a Command. When the button is pressed, it executes the "
            "command, if there is one."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, j3, "Java", t=0.9)
            cur = self.move_hl(tr, j3, None, 1, 1, t=0.6)
            cur = self.move_hl(tr, j3, cur, 3, 5, t=0.9)
            cur = self.move_hl(tr, j3, cur, 7, 11, t=1.0)
        self.clear(0.4)

        head = self.heading("Command in Java: usage", C_ORANGE)
        ju = make_code(cs.CMD_JAVA_USAGE, "java", max_w=7.0, max_h=4.4).move_to(LEFT * 3.2 + DOWN * 0.2)
        out = out_panel(cs.CMD_PY_OUTPUT).move_to(RIGHT * 4.0 + DOWN * 0.2)
        with self.say(
            "Usage is the same idea. Set a light on command, press the button, then set a light off "
            "command, and press again. The output matches the Python version."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, ju, "Java", t=0.9)
            cur = self.move_hl(tr, ju, None, 3, 4, t=0.8)
            cur = self.move_hl(tr, ju, cur, 6, 7, t=0.8)
            self.run(tr, FadeIn(out), t=1.0)
        self.clear()

        # ---- undo and queues ----------------------------------------------
        head = self.heading("The powerful extension: undo and queues", C_ORANGE)
        light = VGroup(
            Circle(radius=0.6, color=C_GRAY, fill_color=C_GRAY, fill_opacity=0.35, stroke_width=5),
            mk_text("Light", 20),
        ).move_to(LEFT * 4.6 + UP * 1.2)
        state = mk_text("OFF", 26, C_GRAY).next_to(light, DOWN, buff=0.2)
        cmd_obj = mk_box("LightOnCommand", C_ORANGE, w=3.4, h=0.9, fs=20, mono=True).move_to(LEFT * 0.3 + UP * 1.2)
        hist_box = RoundedRectangle(corner_radius=0.12, width=3.6, height=2.6, color=C_GRAY, stroke_width=3).move_to(RIGHT * 4.4 + UP * 0.6)
        hist_lbl = mk_text("history", 22, C_GRAY).next_to(hist_box, UP, buff=0.12)
        stored = mk_box("LightOnCommand", C_ORANGE, w=3.2, h=0.8, fs=18, mono=True).move_to(hist_box.get_bottom() + UP * 0.6)
        steps = VGroup(
            mk_text("1. execute() turns the light ON", 24),
            mk_text("2. the command is saved in history", 24),
            mk_text("3. undo() reverses it: the light is OFF again", 24),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(DOWN * 2.4)

        with self.say(
            "Here is why this pattern is so powerful. Because a command is an object, a program can "
            "store it, queue it, log it, or pair it with an undo operation. Watch. The light begins "
            "off. Executing the light on command turns it on, and the command is saved in a history."
        ) as tr:
            self.run(tr, FadeIn(head), FadeIn(light), FadeIn(state), FadeIn(hist_box), FadeIn(hist_lbl), t=1.0)
            self.run(tr, FadeIn(cmd_obj, shift=DOWN * 0.2), FadeIn(steps[0], shift=RIGHT * 0.2), t=1.0)
            self.fan(tr, cmd_obj, [light], C_GREEN, t=0.8, label="execute()")
            self.run(
                tr,
                light[0].animate.set_fill(C_YELLOW, 0.85).set_stroke(C_YELLOW),
                Transform(state, mk_text("ON", 26, C_YELLOW).move_to(state)),
                t=0.7,
            )
            self.run(tr, ReplacementTransform(cmd_obj.copy(), stored), FadeIn(steps[1], shift=RIGHT * 0.2), t=1.0)
        with self.say(
            "Now the user asks to undo. The program takes the last command from the history, and "
            "calls its undo method, which does the reverse: it turns the light off."
        ) as tr:
            self.run(tr, Indicate(stored, color=C_YELLOW), t=1.0)
            self.fan(tr, stored, [light], C_RED, t=1.0, label="undo()")
            self.run(
                tr,
                light[0].animate.set_fill(C_GRAY, 0.35).set_stroke(C_GRAY),
                Transform(state, mk_text("OFF", 26, C_GRAY).move_to(state)),
                FadeOut(stored),
                FadeIn(steps[2], shift=RIGHT * 0.2),
                t=1.0,
            )
        self.clear()

        head = self.heading("Undo needs an explicit undo() method", C_ORANGE)
        pun = make_code(cs.CMD_PY_UNDO_CMD, "python", max_w=7.0, max_h=5.0).move_to(LEFT * 3.3 + DOWN * 0.3)
        undo_note = VGroup(
            mk_text("The execute-only example", 22, C_RED),
            mk_text("from before cannot undo.", 22, C_RED),
            mk_text("Every command needs", 22, C_WHITE),
            mk_text("its own undo().", 22, C_WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        un_box = SurroundingRectangle(undo_note, color=C_ORANGE, buff=0.25, corner_radius=0.12, stroke_width=3)
        un_g = VGroup(un_box, undo_note).move_to(RIGHT * 4.0 + UP * 0.3)
        with self.say(
            "To implement undo in code, we add an explicit undo method to the command. The earlier "
            "example only had execute, so it could not undo anything. Here, light on command gets an "
            "undo method that does the reverse: it turns the light off."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, pun, "Python", t=0.9)
            cur = self.move_hl(tr, pun, None, 4, 5, t=0.8)
            cur = self.move_hl(tr, pun, cur, 7, 8, t=1.0)
            self.run(tr, FadeIn(un_g), t=1.0)
        self.clear(0.4)

        head = self.heading("Undo needs an explicit undo() method", C_ORANGE)
        pur = make_code(cs.CMD_PY_UNDO_REMOTE, "python", max_w=7.0, max_h=5.0).move_to(LEFT * 3.3 + DOWN * 0.3)
        uo = out_panel(cs.CMD_PY_UNDO_OUTPUT).move_to(RIGHT * 4.0 + DOWN * 0.8)
        uu = make_code(cs.CMD_PY_UNDO_USAGE, "python", max_w=5.2, max_h=2.2).move_to(RIGHT * 4.0 + UP * 1.6)
        with self.say(
            "The remote keeps a history list. Press runs the command and saves it. Undo last pops "
            "the most recent command and calls its undo method."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            tag = self.show_code(tr, pur, "Python", t=0.9)
            cur = self.move_hl(tr, pur, None, 1, 2, t=0.6)
            cur = self.move_hl(tr, pur, cur, 4, 6, t=0.9)
            cur = self.move_hl(tr, pur, cur, 8, 10, t=0.9)
        with self.say(
            "So pressing light on, and then undoing, prints light is on, and then light is off."
        ) as tr:
            self.run(tr, FadeIn(uu), t=1.0)
            self.run(tr, FadeIn(uo), t=1.0)
        self.clear()

        head = self.heading("Where Command is useful", C_ORANGE)
        chips = chip_row(
            ["Job queues", "Task scheduling", "Editor actions (undo, redo)", "Transaction-like workflows"],
            C_ORANGE, fs=24, w=5.6, h=1.0, per_row=2,
        ).move_to(DOWN * 0.1)
        with self.say(
            "Commands show up in job queues, task scheduling, editor actions like undo and redo, "
            "and transaction-like workflows, anywhere an action needs to be passed around, "
            "delayed, recorded, or reversed."
        ) as tr:
            self.run(tr, FadeIn(head), t=0.4)
            self.run(tr, LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in chips], lag_ratio=0.7), t=6.0)
        self.clear()

    # =====================================================================
    # COMPARISON
    # =====================================================================
    def comparison(self):
        head = self.heading("Side by side", C_WHITE)
        widths = [2.4, 5.2, 4.6]
        row_h = 1.25
        header = ["Pattern", "Main question", "What it does"]
        rows = [
            ("Observer", C_PURPLE, "Who needs to know\nwhen something changes?", "Notifies subscribed\nobservers"),
            ("Strategy", C_ORANGE, "Which behavior or\nalgorithm should be used?", "Makes algorithms\ninterchangeable"),
            ("Command", C_ORANGE, "How can a request be\nrepresented and executed?", "Packages an action\nas an object"),
        ]
        x0 = -sum(widths) / 2
        table = VGroup()
        y = 2.0
        # header row
        x = x0
        for i, w in enumerate(widths):
            cell = Rectangle(width=w, height=0.7, color=C_GRAY, stroke_width=2, fill_color=PANEL, fill_opacity=1)
            cell.move_to([x + w / 2, y, 0])
            txt = mk_text(header[i], 24, C_YELLOW).move_to(cell)
            table.add(VGroup(cell, txt))
            x += w
        row_groups = []
        y -= 0.35 + row_h / 2
        for name, color, q, d in rows:
            x = x0
            grp = VGroup()
            for i, w in enumerate(widths):
                cell = Rectangle(width=w, height=row_h, color=C_GRAY, stroke_width=2, fill_color=color if i == 0 else NAVY, fill_opacity=0.28 if i == 0 else 1)
                cell.move_to([x + w / 2, y, 0])
                content = [name, q, d][i]
                txt = mk_text(content, 24 if i == 0 else 22, color if i == 0 else C_WHITE, weight=BOLD if i == 0 else NORMAL).move_to(cell)
                grp.add(VGroup(cell, txt))
                x += w
            row_groups.append(grp)
            y -= row_h

        with self.say(
            "Let us put the three patterns side by side. Observer answers: who needs to know when "
            "something changes? It notifies subscribed observers."
        ) as tr:
            self.run(tr, FadeIn(head), FadeIn(table), t=1.0)
            self.run(tr, FadeIn(row_groups[0], shift=UP * 0.2), t=1.5)
        with self.say(
            "Strategy answers: which behavior or algorithm should be used? It makes algorithms "
            "interchangeable."
        ) as tr:
            self.run(tr, FadeIn(row_groups[1], shift=UP * 0.2), t=1.5)
        with self.say(
            "And Command answers: how can a request be represented and executed? It packages an "
            "action as an object."
        ) as tr:
            self.run(tr, FadeIn(row_groups[2], shift=UP * 0.2), t=1.5)
        self.clear()

        head = self.heading("Remember it like this", C_WHITE)
        m1 = VGroup(mk_text("Observer:", 40, C_PURPLE, weight=BOLD), mk_text("Tell the interested objects.", 36)).arrange(RIGHT, buff=0.4)
        m2 = VGroup(mk_text("Strategy:", 40, C_ORANGE, weight=BOLD), mk_text("Choose how to do it.", 36)).arrange(RIGHT, buff=0.4)
        m3 = VGroup(mk_text("Command:", 40, C_ORANGE, weight=BOLD), mk_text("Package what to do.", 36)).arrange(RIGHT, buff=0.4)
        mem = VGroup(m1, m2, m3).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(UP * 0.4)
        foot = mk_text("Strategy and Command can look alike in a diagram. The intent is what differs.", 24, C_GRAY).move_to(DOWN * 2.6)
        with self.say("Here is a way to remember them. Observer: tell the interested objects.") as tr:
            self.run(tr, FadeIn(head), FadeIn(m1, shift=RIGHT * 0.3), t=1.5)
        with self.say("Strategy: choose how to do it.") as tr:
            self.run(tr, FadeIn(m2, shift=RIGHT * 0.3), t=1.0)
        with self.say("Command: package what to do.") as tr:
            self.run(tr, FadeIn(m3, shift=RIGHT * 0.3), t=1.0)
        with self.say(
            "Just like the patterns from earlier episodes, from Factory Method to Facade, these "
            "solve different problems. Strategy and Command can even look similar in a class "
            "diagram, because both use a simple interface. What differs is the intent: choosing an "
            "algorithm, versus packaging a request."
        ) as tr:
            self.run(tr, FadeIn(foot, shift=UP * 0.2), t=1.5)
        self.clear()

    # =====================================================================
    # KNOWLEDGE CHECK
    # =====================================================================
    def knowledge_check(self):
        head = self.heading("Quick knowledge check", C_YELLOW)
        sub = mk_text("Which pattern fits? Pause the video if you want more time.", 28, C_GRAY).move_to(UP * 0.5)
        with self.say(
            "Time for a quick knowledge check. I will describe a situation, and you pick the "
            "pattern. Pause the video if you want more time."
        ) as tr:
            self.run(tr, FadeIn(head), FadeIn(sub), t=1.2)
        self.clear(0.4)

        quiz = [
            (
                "Question 1",
                ["A stock-price dashboard must update several", "subscribed widgets whenever the price changes."],
                "Observer", C_PURPLE,
                "Observer. The widgets subscribe, and the price source notifies each one.",
                "That is Observer. The widgets subscribe, and the price source notifies every one of them when the price changes.",
                "Question one. A stock price dashboard needs to update several subscribed widgets "
                "whenever the price changes. Which pattern fits?",
            ),
            (
                "Question 2",
                ["An application should let the user switch", "between different discount calculations."],
                "Strategy", C_ORANGE,
                "Strategy. Each discount is an interchangeable algorithm.",
                "That is Strategy. Each discount calculation is an interchangeable algorithm behind one interface.",
                "Question two. An application should let the user switch between different discount "
                "calculations. Which pattern fits?",
            ),
            (
                "Question 3",
                ["A text editor must represent user actions so", "they can be queued or potentially undone."],
                "Command", C_ORANGE,
                "Command. Each action becomes an object that can be stored or undone.",
                "That is Command. Each user action becomes an object that can be stored, queued, and given an undo operation.",
                "Question three. A text editor needs to represent user actions so they can be queued "
                "or potentially undone. Which pattern fits?",
            ),
        ]
        for qhead, qlines, answer, acolor, expl, expl_nar, q_nar in quiz:
            qh = mk_text(qhead, 34, C_YELLOW).to_edge(UP, buff=0.5)
            qt = VGroup(*[mk_text(s, 30) for s in qlines]).arrange(DOWN, buff=0.15).move_to(UP * 1.5)
            qbox = SurroundingRectangle(qt, color=C_GRAY, buff=0.3, corner_radius=0.15, stroke_width=2)
            opts = VGroup(
                mk_box("Observer", C_PURPLE, w=3.3, h=1.0, fs=28),
                mk_box("Strategy", C_ORANGE, w=3.3, h=1.0, fs=28),
                mk_box("Command", C_ORANGE, w=3.3, h=1.0, fs=28),
            ).arrange(RIGHT, buff=0.5).move_to(DOWN * 0.7)
            ans_box = {"Observer": opts[0], "Strategy": opts[1], "Command": opts[2]}[answer]
            ex = mk_text(expl, 26, C_GREEN).move_to(DOWN * 2.6)
            if ex.width > 12.4:
                ex.scale_to_fit_width(12.4)
            with self.say(q_nar) as tr:
                self.run(tr, FadeIn(qh), FadeIn(qbox), FadeIn(qt), t=1.2)
                self.run(tr, LaggedStart(*[FadeIn(o) for o in opts], lag_ratio=0.2), t=1.0)
            self.wait(2.5)
            with self.say(expl_nar) as tr:
                self.run(
                    tr,
                    ans_box[0].animate.set_fill(C_GREEN, 0.6).set_stroke(C_GREEN),
                    ans_box.animate.scale(1.12),
                    t=0.8,
                )
                self.run(tr, FadeIn(ex, shift=UP * 0.2), t=1.0)
            self.clear(0.5)

    # =====================================================================
    # CLOSING
    # =====================================================================
    def closing(self):
        head = self.heading("What you learned today", C_WHITE)
        boxes = VGroup(
            mk_box("Observer", C_PURPLE, w=3.2, h=0.9, fs=28),
            mk_box("Strategy", C_ORANGE, w=3.2, h=0.9, fs=28),
            mk_box("Command", C_ORANGE, w=3.2, h=0.9, fs=28),
        ).arrange(DOWN, buff=0.45)
        texts = [
            mk_text("react to changes", 28),
            mk_text("switch algorithms without rewriting the client", 28),
            mk_text("execute, store, queue, or reverse an action", 28),
        ]
        for bx, tx in zip(boxes, texts):
            tx.next_to(bx, RIGHT, buff=0.5)
        summary = VGroup(boxes, *texts)
        if summary.width > 12.4:
            summary.scale_to_fit_width(12.4)
        summary.move_to(UP * 0.3)
        s1 = VGroup(boxes[0], texts[0])
        s2 = VGroup(boxes[1], texts[1])
        s3 = VGroup(boxes[2], texts[2])
        secret = mk_text("Recognize the problem. Choose the simplest design that solves it.", 28, C_YELLOW).move_to(DOWN * 2.6)
        if secret.width > 12.6:
            secret.scale_to_fit_width(12.6)

        with self.say(
            "Today, you learned three ways to organize behavior. Observer lets objects react to "
            "changes. Strategy lets you switch algorithms without rewriting the client."
        ) as tr:
            self.run(tr, FadeIn(head), FadeIn(s1, shift=RIGHT * 0.3), t=1.6)
            self.run(tr, FadeIn(s2, shift=RIGHT * 0.3), t=1.6)
        with self.say(
            "Command turns an action into an object that can be executed, and potentially stored, "
            "queued, or reversed."
        ) as tr:
            self.run(tr, FadeIn(s3, shift=RIGHT * 0.3), t=1.6)
        with self.say(
            "The secret is not to use every pattern everywhere. It is to recognize the problem, "
            "and choose the simplest design that solves it."
        ) as tr:
            self.run(tr, FadeIn(secret, shift=UP * 0.2), t=1.5)
        self.clear()

        bubble = RoundedRectangle(corner_radius=0.3, width=9.6, height=1.9, color=C_BLUE, fill_color=C_BLUE, fill_opacity=0.18, stroke_width=4).move_to(UP * 1.4)
        btxt = VGroup(
            mk_text("Which pattern was easiest to understand?", 32),
            mk_text("Tell me in the comments.", 28, C_GRAY),
        ).arrange(DOWN, buff=0.2).move_to(bubble)
        nxt_k = mk_text("Next time, Episode 5", 28, C_GRAY)
        nxt = mk_text("State, Template Method, and Chain of Responsibility", 34, C_ORANGE, weight=BOLD)
        nxt_g = VGroup(nxt_k, nxt).arrange(DOWN, buff=0.25).move_to(DOWN * 1.5)
        if nxt_g.width > 12.6:
            nxt_g.scale_to_fit_width(12.6)
        with self.say(
            "Which pattern did you find easiest to understand? Tell me in the comments."
        ) as tr:
            self.run(tr, FadeIn(bubble), FadeIn(btxt), t=1.3)
        with self.say(
            "In the next episode, we will explore State, Template Method, and Chain of "
            "Responsibility."
        ) as tr:
            self.run(tr, FadeIn(nxt_g, shift=UP * 0.2), t=1.5)
        self.clear()

        e1 = mk_text("The Art of Writing Better Code", 50, C_WHITE, weight=BOLD)
        e2 = mk_text("Design Patterns from Zero", 34, C_BLUE)
        eg = VGroup(e1, e2).arrange(DOWN, buff=0.35).move_to(UP * 0.8)
        sub_btn = mk_box("SUBSCRIBE", C_RED, w=3.6, h=0.95, fs=30, fill=0.8).move_to(DOWN * 1.8)
        with self.say(
            "Thanks for watching. If this helped you, subscribe, so you do not miss the rest of the "
            "playlist. See you in the next episode."
        ) as tr:
            self.run(tr, FadeIn(eg, shift=UP * 0.3), t=1.5)
            self.run(tr, FadeIn(sub_btn, shift=UP * 0.2), t=1.0)
            self.run(tr, Indicate(sub_btn, color=C_YELLOW, scale_factor=1.15), t=1.0)
        self.wait(1.0)
        self.clear(1.0)
